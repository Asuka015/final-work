import os
import requests
import time

def download_file(url, save_path):
    # 如果文件已经存在且大小正常，跳过
    if os.path.exists(save_path) and os.path.getsize(save_path) > 1024 * 1024:
        return

    print(f"开始下载: {os.path.basename(save_path)}")
    for i in range(3): # 最多尝试 3 次
        try:
            with requests.get(url, stream=True, timeout=30) as r:
                r.raise_for_status()
                with open(save_path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        f.write(chunk)
            print(f"✅ 下载成功: {os.path.basename(save_path)}")
            return
        except Exception as e:
            print(f"❌ 第 {i+1} 次尝试失败: {e}")
            time.sleep(5) # 等 5 秒再试

# 配置信息
base_url = "https://dataserv.ub.tum.de/s/m1524895/download?path=%2F5.625deg%2F{var}&files={var}_{year}_5.625deg.nc"
save_dir = r"E:\final work\WeatherData\archive"
os.makedirs(save_dir, exist_ok=True)

# 为了今晚能出图，先只下 2010 年的所有变量
variables = ["2m_temperature", "10m_u_component_of_wind", "10m_v_component_of_wind", "total_cloud_cover", "total_precipitation"]
year = 2010

for var in variables:
    url = base_url.format(var=var, year=year)
    save_path = os.path.join(save_dir, f"{var}_{year}_5.625deg.nc")
    download_file(url, save_path)