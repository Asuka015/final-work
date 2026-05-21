import xarray as xr
import os

# 定义你的路径
path = r"E:\final work\WeatherData\archive\2m_temperature_1979_5.625deg.nc"

if os.path.exists(path):
    print("--- ✅ 路径检测成功！ ---")
    ds = xr.open_dataset(path)
    print("数据读取成功，包含以下变量：")
    print(ds.data_vars)
else:
    print("--- ❌ 路径不对，请检查文件名或文件夹名是否拼错 ---")
    print(f"当前尝试的路径是: {path}")