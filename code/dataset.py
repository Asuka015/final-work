import xarray as xr
import torch
from torch.utils.data import Dataset
import numpy as np
import os

class WeatherDataset(Dataset):
    def __init__(self, folder_path, years, input_steps=24, lead_time=24):
        self.input_steps = input_steps
        self.lead_time = lead_time
        
        # 1. 定义你要整合的所有变量（对应你下载的文件名开头）
        self.var_names = [
            "2m_temperature", 
            "10m_u_component_of_wind", 
            "10m_v_component_of_wind", 
            "total_cloud_cover", 
            "total_precipitation"
        ]
        
        # 对应 nc 文件内部的变量名（WeatherBench 标准）
        self.nc_keys = ['t2m', 'u10', 'v10', 'tcc', 'tp']
        
        all_vars_data = []
        
        # 2. 循环读取并合并变量
        for var, key in zip(self.var_names, self.nc_keys):
            files = [os.path.join(folder_path, f"{var}_{y}_5.625deg.nc") for y in years]
            print(f"正在载入变量: {key} ...")
            
            # 使用 chunks 实现 Dask 延迟加载，防止内存撑爆
            ds = xr.open_mfdataset(files, combine='by_coords', chunks={'time': 100})
            data = ds[key].values  # (Time, Lat, Lon)
            
            # 3. 独立归一化（不同变量量级不同，必须分开归一化）
            mean = data.mean()
            std = data.std()
            data = (data - mean) / std
            
            all_vars_data.append(data)
        
        # 4. 堆叠数据: (Variable, Time, Lat, Lon) -> 转换维度为 (Time, Variable, Lat, Lon)
        self.data = np.stack(all_vars_data, axis=1) 
        print(f"数据集构建完成！最终维度: {self.data.shape}")

    def __len__(self):
        return len(self.data) - self.input_steps - self.lead_time

    def __getitem__(self, idx):
        # x 维度: (input_steps, Variable, Lat, Lon) -> 比如 (24, 5, 32, 64)
        x = self.data[idx : idx + self.input_steps]
        # y 维度: (Variable, Lat, Lon) -> 预测 5 个变量的未来状态
        y = self.data[idx + self.input_steps + self.lead_time]

        return torch.tensor(x, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)