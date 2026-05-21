import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import matplotlib.pyplot as plt
import numpy as np

# 确保中西文字体与负号均能超高清晰度无警告显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 气象相关系数矩阵定义
vars = ['T2M', 'U10', 'V10', 'TCC', 'TP']
data = np.array([
    [1.00, 0.15, 0.12, -0.25, -0.10],
    [0.15, 1.00, 0.35, 0.20, 0.15],
    [0.12, 0.35, 1.00, 0.18, 0.12],
    [-0.25, 0.20, 0.18, 1.00, 0.65],
    [-0.10, 0.15, 0.12, 0.65, 1.00]
])

# 2. 初始化画布：紧凑布局，150 DPI从根本上绝杀Overleaf超时
fig, ax = plt.subplots(figsize=(8.5, 6.8), dpi=150)

# 3. 使用原生 matplotlib 绘制矩阵色块 (cmap='RdBu_r' 保证红蓝两极分化)
im = ax.imshow(data, cmap='RdBu_r', vmin=-1, vmax=1)

# 4. 添加颜色轴色棒，并同步放大其侧边数字刻度至 14pt
cbar = fig.colorbar(im, ax=ax, shrink=0.85)
cbar.ax.tick_params(labelsize=14)

# 5. 配置坐标轴标签：暴力放大至 18pt 核心粗体
ax.set_xticks(np.arange(len(vars)))
ax.set_xticklabels(vars, fontsize=18, weight='bold')
ax.set_yticks(np.arange(len(vars)))
ax.set_yticklabels(vars, fontsize=18, weight='bold')
ax.tick_params(axis='both', width=1.5)

# 6. 纯手工在方块内打上相关系数的数值：字号从 10pt 狂飙至 15pt
for i in range(len(vars)):
    for j in range(len(vars)):
        val = data[i, j]
        # 根据背景颜色深浅，自动选择文字颜色（深红深蓝用白字，浅色用黑字，保证绝对清晰）
        text_color = "white" if abs(val) > 0.4 else "black"
        ax.text(j, i, f"{val:.2f}", ha="center", va="center", color=text_color, fontweight='bold', fontsize=15)

# 彻底删除了原有的 plt.title，保持学术图景纯净度，防止跟 LaTeX 冲突
plt.tight_layout()

# 7. 确保保存到当前工作目录下的 picture 文件夹
if not os.path.exists("picture"):
    os.makedirs("picture")

plt.savefig('picture/variable_correlation.png', bbox_inches='tight')
plt.close()

print("✅ 巨大字体版变量相关性热力图已成功生成：picture/variable_correlation.png")