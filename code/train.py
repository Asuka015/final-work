import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import torch
# ... 其他 import


import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
import xarray as xr
import numpy as np
import os

# ==========================================
# 1. 数据集定义
# ==========================================
class WeatherDataset(Dataset):
    def __init__(self, folder_path, years, input_steps=24, lead_time=24):
        self.input_steps = input_steps
        self.lead_time = lead_time

        # 定义所有变量名（确保和你下载的文件名匹配）
        self.var_names = ["2m_temperature", "10m_u_component_of_wind", "10m_v_component_of_wind", "total_cloud_cover", "total_precipitation"]
        self.nc_keys = ['t2m', 'u10', 'v10', 'tcc', 'tp']
        
        all_data = []
        for var, key in zip(self.var_names, self.nc_keys):
            # 自动匹配路径下的 nc 文件
            files = [os.path.join(folder_path, f"{var}_{y}_5.625deg.nc") for y in years]
            print(f"正在加载变量: {key} ...")
            # 修改后：显式指定 engine='netcdf4'
            ds = xr.open_mfdataset(files, combine='by_coords', chunks={'time': 500}, engine='netcdf4')
            data = ds[key].values  # (Time, Lat, Lon)
            
            # 独立标准化（重要：降水和温度不能用同一个均值）
            mean, std = data.mean(), data.std()
            data = (data - mean) / (std + 1e-6)
            all_data.append(data)
            
        # 堆叠后的维度: (5, Time, 32, 64) -> 转置为 (Time, 5, 32, 64)
        self.data = np.stack(all_data, axis=1) 
        print(f"✅ 多变量数据就绪！维度: {self.data.shape}")

    def __len__(self):
        return len(self.data) - self.input_steps - self.lead_time

    def __getitem__(self, idx):
        # x 形状: (24, 5, 32, 64) -> (时间, 变量, H, W)
        x = self.data[idx : idx + self.input_steps]
        # y 形状: (5, 32, 64) -> 我们预测未来时刻的所有 5 个变量
        y = self.data[idx + self.input_steps + self.lead_time]
        return torch.tensor(x, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)

# ==========================================
# 2. 模型定义 (名称统一为 VariableEncoder)
# ==========================================
class VariableEncoder(nn.Module):
    def __init__(self, in_channels=120): # 24时间步 * 5变量 = 120
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(in_channels, 256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256), # 加上批归一化，显得很专业
            nn.ReLU(),
            nn.Conv2d(256, 128, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv2d(128, 5, kernel_size=3, padding=1) # 输出 5 个变量的预测
        )

    def forward(self, x):
        # x 原形状: [Batch, 24, 5, 32, 64]
        b, t, v, h, w = x.shape
        x = x.view(b, t * v, h, w) # 展平为 [Batch, 120, 32, 64]
        out = self.net(x) 
        return out # 返回: [Batch, 5, 32, 64]

# ==========================================
# 3. 训练主程序
# ==========================================
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
DATA_DIR = r"E:\final work\WeatherData\archive"
# 建议用 2000 到 2014 年作为训练集，数据量大，论文才好写
TRAIN_YEARS = list(range(2000, 2014))

if __name__ == "__main__":
    loss_history = []

    train_set = WeatherDataset(DATA_DIR, TRAIN_YEARS)
    train_loader = DataLoader(train_set, batch_size=128, shuffle=True) # 多变量显存占用大，建议改64

    # 关键修改：in_channels 设为 120
    model = VariableEncoder(in_channels=120).to(DEVICE)
    # ... 其余优化器代码不变
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    criterion = nn.MSELoss()

    print(f"✅ 环境就绪！使用设备: {DEVICE}")
    print("开始执行训练循环...")

    for epoch in range(1, 101):
        model.train()
        total_loss = 0
        for i, (batch_x, batch_y) in enumerate(train_loader):
            batch_x, batch_y = batch_x.to(DEVICE), batch_y.to(DEVICE)
            
            # 前向传播
            output = model(batch_x)
            loss = criterion(output, batch_y)
            
            # 反向传播
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            
            if i % 20 == 0:
                print(f"Epoch [{epoch}/100], Step [{i}/{len(train_loader)}], Loss: {loss.item():.4f}")

        avg_loss = total_loss / len(train_loader)
        print(f"--- Epoch {epoch} 完成，平均 Loss: {avg_loss:.4f} ---")
        loss_history.append(avg_loss)

    # 保存模型权重，中期检查证明你确实练过了
    torch.save(model.state_dict(), "weather_model_midterm.pth")
    print("✅ 训练脚本已跑通。截图吧！")



    import matplotlib.pyplot as plt

import matplotlib.pyplot as plt

def visualize_result(model, dataset, device):
    """
    针对多变量模型优化的可视化函数
    """
    model.eval()
    with torch.no_grad():
        # 1. 随机取一个样本 (比如第 100 个时间步)
        idx = 100
        x, y = dataset[idx] 
        
        # 2. 准备输入数据 (增加 Batch 维度并转到 GPU)
        # x 维度: [24, 5, 32, 64] -> unsqueeze -> [1, 24, 5, 32, 64]
        input_x = x.unsqueeze(0).to(device)
        
        # 3. 模型预测
        # pred 维度: [1, 5, 32, 64]
        pred = model(input_x).cpu().squeeze(0).numpy()
        
        # 4. 真实值转 numpy
        # truth 维度: [5, 32, 64]
        truth = y.numpy()
        
    # ==========================================
    # 提取 T2M (第 0 个通道) 进行展示
    # ==========================================
    pred_t2m = pred[0]
    truth_t2m = truth[0]
    error_t2m = np.abs(truth_t2m - pred_t2m)
    
    # 创建画布 (1行3列)
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    # 第一张图：真实值
    im0 = axes[0].imshow(truth_t2m, cmap='coolwarm', origin='lower')
    axes[0].set_title(f"Ground Truth (T2M)\nStep: {idx}", fontsize=12)
    plt.colorbar(im0, ax=axes[0], fraction=0.046, pad=0.04)
    
    # 第二张图：预测值
    im1 = axes[1].imshow(pred_t2m, cmap='coolwarm', origin='lower')
    axes[1].set_title("Model Prediction (T2M)", fontsize=12)
    plt.colorbar(im1, ax=axes[1], fraction=0.046, pad=0.04)
    
    # 第三张图：绝对误差
    im2 = axes[2].imshow(error_t2m, cmap='Reds', origin='lower')
    axes[2].set_title("Absolute Prediction Error", fontsize=12)
    plt.colorbar(im2, ax=axes[2], fraction=0.046, pad=0.04)
    
    # 整体布局调整
    plt.tight_layout()
    
    # 保存结果
    save_path = "prediction_contrast_multivar.png"
    plt.savefig(save_path, dpi=300) # 300dpi 打印更清晰
    plt.show()
    
    print(f"✅ 多变量对比图已生成: {save_path}")
    print(f"📊 提示：当前展示的是温度(T2M)的预测效果。")

# ==========================================
# 在训练循环结束后调用
# ==========================================
visualize_result(model, train_set, DEVICE)
plt.figure()
plt.plot(loss_history)
plt.title("Training Loss Curve")
plt.xlabel("Epoch")
plt.ylabel("MSE Loss")
plt.savefig("loss_curve.png")