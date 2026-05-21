import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import torch
import torch.nn as nn
from torch.utils.data import Dataset
import xarray as xr
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. 拷贝自你 train.py 的绝对正确的模型
# ==========================================
class VariableEncoder(nn.Module):
    def __init__(self, in_channels=120): # 24时间步 * 5变量 = 120
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(in_channels, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.Conv2d(256, 128, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv2d(128, 5, kernel_size=3, padding=1) # 输出 5 个变量的预测
        )

    def forward(self, x):
        b, t, v, h, w = x.shape
        x = x.view(b, t * v, h, w)
        out = self.net(x) 
        return out

# ==========================================
# 2. 拷贝自你 train.py 的绝对正确的数据集
# ==========================================
class WeatherDataset(Dataset):
    def __init__(self, folder_path, years, input_steps=24, lead_time=24):
        self.input_steps = input_steps
        self.lead_time = lead_time
        self.var_names = ["2m_temperature", "10m_u_component_of_wind", "10m_v_component_of_wind", "total_cloud_cover", "total_precipitation"]
        self.nc_keys = ['t2m', 'u10', 'v10', 'tcc', 'tp']
        all_data = []
        for var, key in zip(self.var_names, self.nc_keys):
            files = [os.path.join(folder_path, f"{var}_{y}_5.625deg.nc") for y in years]
            print(f"正在加载变量: {key} ...")
            ds = xr.open_mfdataset(files, combine='by_coords', chunks={'time': 500}, engine='netcdf4')
            data = ds[key].values  
            mean, std = data.mean(), data.std()
            data = (data - mean) / (std + 1e-6)
            all_data.append(data)
        self.data = np.stack(all_data, axis=1) 
        print(f"✅ 多变量数据就绪！维度: {self.data.shape}")

    def __len__(self):
        return len(self.data) - self.input_steps - self.lead_time

    def __getitem__(self, idx):
        x = self.data[idx : idx + self.input_steps]
        y = self.data[idx + self.input_steps + self.lead_time]
        return torch.tensor(x, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)

# ==========================================
# 3. 专属 U10 风场画图主逻辑
# ==========================================
def main():
    DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    DATA_DIR = r"E:\final work\WeatherData\archive"
    
    # 为了画图快，只加载最后一年 (比如2013) 就能抽出样本，不用全量加载浪费时间
    DRAW_YEARS = [2013] 
    
    print("⏳ 正在加载测试数据集 (为加快速度，仅加载单年数据)...")
    test_set = WeatherDataset(DATA_DIR, DRAW_YEARS)
    
    print("⏳ 正在加载训练好的模型权重...")
    model = VariableEncoder(in_channels=120).to(DEVICE)
    model.load_state_dict(torch.load("weather_model_midterm.pth", map_location=DEVICE))
    model.eval()
    
    # 抽取第 100 个时间步
    idx = 100
    x, y = test_set[idx]
    input_x = x.unsqueeze(0).to(DEVICE)
    
    with torch.no_grad():
        pred = model(input_x).cpu().squeeze(0).numpy()
        
    truth = y.numpy()
    
    # ==================================================
    # ⚠️ 关键点：提取 U10 风场 (在 5 个变量中排第 1 个)
    # ==================================================
    channel_idx = 1
    pred_u10 = pred[channel_idx]
    truth_u10 = truth[channel_idx]
    error_u10 = np.abs(truth_u10 - pred_u10)
    
    print("🎨 正在绘制 U10 风场三联图...")
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    # 第一张图：真实值
    im0 = axes[0].imshow(truth_u10, cmap='viridis', origin='lower')
    axes[0].set_title(f"Ground Truth (U10 Wind)\nStep: {idx}", fontsize=12)
    plt.colorbar(im0, ax=axes[0], fraction=0.046, pad=0.04)
    
    # 第二张图：预测值 (锁定色阶保证对比严谨)
    vmin, vmax = np.min(truth_u10), np.max(truth_u10)
    im1 = axes[1].imshow(pred_u10, cmap='viridis', origin='lower', vmin=vmin, vmax=vmax)
    axes[1].set_title("Model Prediction (U10 Wind)", fontsize=12)
    plt.colorbar(im1, ax=axes[1], fraction=0.046, pad=0.04)
    
    # 第三张图：绝对误差
    im2 = axes[2].imshow(error_u10, cmap='Reds', origin='lower')
    axes[2].set_title(f"Absolute Prediction Error\nMax: {np.max(error_u10):.3f}", fontsize=12)
    plt.colorbar(im2, ax=axes[2], fraction=0.046, pad=0.04)
    
    plt.tight_layout()
    save_path = "wind_u10_visual.png"
    plt.savefig(save_path, dpi=300)
    
    print(f"✅ U10 风场对比大图已完美生成: {save_path}！赶快去写进论文里吧！")

if __name__ == "__main__":
    main()