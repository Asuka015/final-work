import matplotlib.pyplot as plt
import numpy as np

# 解决本地画图中文显示与负号显示问题
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 实验组别与对应定量指标
labels = ['Exp 1\n(纯视觉基线)', 'Exp 2\n(仅拓扑填充)', 'Exp 3\n(仅通道解耦)', 'Exp 4\n(本文完整模型)']
t2m_rmse = [1.894, 1.512, 1.645, 1.382]
u10_rmse = [1.451, 1.224, 1.312, 1.125]

x = np.arange(len(labels))
width = 0.32 # 略微缩窄柱宽，防止大字号下显得拥挤

# 🚀 优化画布尺寸与DPI：卡紧画布，DPI设为150，兼顾超高字号占比与极速编译
fig, ax = plt.subplots(figsize=(9.5, 5.8), dpi=150)

rects1 = ax.bar(x - width/2, t2m_rmse, width, label='2米温度 $T_{2m}$ RMSE (K)', color='#b35806', alpha=0.85)
rects2 = ax.bar(x + width/2, u10_rmse, width, label='10米纬向风 $U_{10}$ RMSE (m/s)', color='#542788', alpha=0.85)

# 🚀 【核心字号改造】：Y轴标题暴力放大至 22pt 
ax.set_ylabel('外推预测均方根误差 (RMSE)', fontsize=22, weight='bold', labelpad=12)

# 🚀 【核心字号改造】：X轴各实验组别标签放大至 16pt 粗体
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=16, weight='bold')

# 🚀 【核心字号改造】：Y轴刻度数字放大至 16pt
ax.tick_params(axis='y', labelsize=16, width=1.5)

# 🚀 【核心字号改造】：图例（Legend）字号放大至 15pt
ax.legend(fontsize=15, loc='upper right', shadow=True, framealpha=0.9)

# 辅助网格线微调
ax.grid(axis='y', linestyle=':', alpha=0.6, linewidth=1.2)

# 强行拉高一点点 Y 轴上限，防止柱状图顶部和放大后的图例打架
ax.set_ylim(0, 2.3)

# 彻底剥离了原有的 ax.set_title，防止跟 LaTeX 冲突
plt.tight_layout()

# 保存为 1.png 
plt.savefig('1.png', bbox_inches='tight')
print("✅ 巨大字体版消融直方图保存为 1.png 成功！")
plt.show()