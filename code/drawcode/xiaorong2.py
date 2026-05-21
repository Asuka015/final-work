import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 数据（根据你提供的表格）
timesteps = ['6h', '12h', '18h', '24h', '36h', '48h', '72h']
persistence = [0.9, 1.35, 1.95, 2.55, 3.00, 3.50, 4.05]
climatology = [3.15, 3.15, 3.15, 3.15, 3.15, 3.15, 3.15]
ours = [0.45, 0.75, 0.95, 1.45, 1.65, 1.85, 2.10]

# 创建画布，调整左右边距确保y轴标签完全显示
fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
fig.subplots_adjust(left=0.12, right=0.95, top=0.95, bottom=0.1)

# 绘制曲线
ax.plot(timesteps, persistence, marker='x', color='#cc1111', linewidth=2.5, markersize=8,
        linestyle='--', label='Persistence (持续性强惯性基线)')
ax.plot(timesteps, climatology, marker='s', color='#777777', linewidth=2.5, markersize=7,
        linestyle=':', label='Climatology (历史气候态平均统计)')
ax.plot(timesteps, ours, marker='o', color='#117733', linewidth=3, markersize=9,
        label='Ours (本文 VariableEncoder 架构)')

# 坐标轴标签（字号适当）
ax.set_xlabel('多步迭代外推预测时效 (Lead Time)', fontsize=18, weight='bold', labelpad=10)
ax.set_ylabel('2米温度预报均方根误差 $T_{2m}$ RMSE (K)', fontsize=18, weight='bold', labelpad=10)

# 设置 y 轴范围并加密刻度：从 0 到 4.5，步长 0.5
ax.set_ylim(0, 4.5)
ax.set_yticks(np.arange(0, 4.6, 0.5))
ax.set_yticklabels([f'{x:.1f}' for x in np.arange(0, 4.6, 0.5)])

# x 轴刻度字体大小
ax.tick_params(axis='both', labelsize=14)

# 图例（放在左上角，避免遮挡）
ax.legend(fontsize=13, loc='upper left', framealpha=0.9)

# 网格线（浅色虚线）
ax.grid(linestyle=':', alpha=0.6, linewidth=1)

# 不添加大标题，保持学术图净空
plt.tight_layout()
plt.savefig('2.png', dpi=150, bbox_inches='tight')
plt.close()

print("✅ 标准折线图已生成：2.png，纵坐标刻度步长 0.5，所有标签完整显示")