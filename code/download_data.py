import requests
import os

url = "https://dataserv.ub.tum.de/s/m1524895/download?path=%2F5.625deg%2Fgeopotential_500&files=geopotential_500_5.625deg.zip"

save_path = r"E:\final work\WeatherData\geo.zip"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, stream=True)

with open(save_path, "wb") as f:
    for chunk in response.iter_content(1024*1024):
        if chunk:
            f.write(chunk)

print("下载完成")