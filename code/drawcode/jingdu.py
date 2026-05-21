import matplotlib.pyplot as plt
import numpy as np
import os
from mpl_toolkits.axes_grid1 import make_axes_locatable

plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 模拟数据
grid = np.zeros((32, 64))
grid[4:-4, 8:-8] = 0.4          # 内部区域
grid[10:22, :4] = 0.8           # 西边界强正
grid[10:22, -4:] = -0.8         # 东边界强负

fig, ax = plt.subplots(figsize=(10, 10), dpi=180)
im = ax.imshow(grid, cmap='twilight', origin='lower')

# 边界线
ax.axvline(x=0, color='black', lw=2.5, linestyle='-')
ax.axvline(x=63, color='black', lw=2.5, linestyle='-')

# 红色边界文字
ax.text(10, 16, "西边界 (0°)", color='red', ha='center', va='center',
        fontsize=20, fontweight='bold')
ax.text(54, 16, "东边界 (360°)", color='red', ha='center', va='center',
        fontsize=20, fontweight='bold')

# 核心计算域文字（与红字Y对齐）
ax.text(32, 16, "全球流体核心计算域\n[32 × 64]", color='black', ha='center', va='center',
        fontsize=22, fontweight='bold')

# 坐标轴
ax.set_xticks([0, 16, 32, 48, 63])
ax.set_xticklabels(['0°E', '90°E', '180°E', '270°W', '360°E'], fontsize=20)
ax.set_yticks([0, 16, 31])
ax.set_yticklabels(['90°S', '0°', '90°N'], fontsize=20)
ax.tick_params(axis='both', labelsize=20, width=2, length=8)

# 色条：添加详细说明，使用换行使标签更清晰
divider = make_axes_locatable(ax)
cax = divider.append_axes("right", size="5%", pad=0.3)
cbar = plt.colorbar(im, cax=cax)
cbar.set_label('数值', fontsize=20)
cbar.ax.tick_params(labelsize=14)   # 标签较长，适当缩小但仍可读
cbar.set_ticks([-0.8, -0.4, 0, 0.4, 0.8])
cbar.set_ticklabels(['-0.8\n(东边界强负)', '-0.4', '0\n(背景)', '0.4\n(内部域)', '0.8\n(西边界强正)'])

# 保存
if not os.path.exists("picture"):
    os.makedirs("picture")
plt.tight_layout()
plt.savefig("picture/longitude_periodic_padding.png", bbox_inches='tight', dpi=180)
plt.close()

print("✅ 色条已添加详细说明（东边界强负、背景、内部域、西边界强正）")