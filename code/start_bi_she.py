import xarray as xr
import torch
import os

# 1. 你的数据绝对路径（使用了 r 前缀处理空格和反斜杠）
data_path = r"E:\final work\WeatherData\archive\2m_temperature_1979_5.625deg.nc"

def check_everything():
    print("--- 毕设环境启动检查 ---")
    
    # 检查 PyTorch
    if torch.cuda.is_available():
        print(f"✅ 显卡就绪: {torch.cuda.get_device_name(0)}")
    else:
        print("💡 显卡未调用，目前使用 CPU（前期调试没问题）")
        
    # 检查数据读取
    if os.path.exists(data_path):
        print("✅ 数据文件路径正确！")
        ds = xr.open_dataset(data_path)
        
        # 打印数据维度：你应该能看到 time=8760, lat=32, lon=64
        print("\n数据维度信息：")
        print(ds.dims)
        
        # 尝试提取第一个时刻的温度数据
        temp_sample = ds.t2m.isel(time=0).values
        print(f"\n✅ 成功提取特征矩阵，形状为: {temp_sample.shape}")
    else:
        print("❌ 找不到文件！请检查路径是否包含多余空格或文件名拼写。")

if __name__ == "__main__":
    check_everything()