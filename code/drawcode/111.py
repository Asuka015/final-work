import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 数据（你提供的逐小时真实值，0h-23h）
hours = list(range(24))
t2m = [0.500, 0.510, 0.530, 0.550, 0.560, 0.590, 0.590, 0.600,
       0.620, 0.640, 0.650, 0.660, 0.700, 0.710, 0.720, 0.730,
       0.750, 0.760, 0.780, 0.790, 0.800, 0.810, 0.820, 0.830]
u10 = [0.500, 0.500, 0.520, 0.540, 0.550, 0.560, 0.580, 0.610,
       0.630, 0.650, 0.680, 0.690, 0.720, 0.740, 0.770, 0.790,
       0.820, 0.850, 0.870, 0.900, 0.910, 0.920, 0.930, 0.940]

fig, ax = plt.subplots(figsize=(10, 6), dpi=150)

# 绘制两条平滑曲线（直接连线，非阶梯）
ax.plot(hours, t2m, 'b-o', linewidth=2, markersize=4, label='T2M (Temperature)')
ax.plot(hours, u10, 'r-s', linewidth=2, markersize=4, label='U10 (Wind Speed)')

# 仅修改字体大小，不改变坐标轴刻度数量
ax.set_xlabel('预报时效 (Lead Time / h)', fontsize=20, weight='bold')
ax.set_ylabel('均方根误差 RMSE', fontsize=20, weight='bold')
ax.tick_params(axis='both', labelsize=20)   # 刻度标签字体放大到20px
ax.legend(fontsize=20, loc='upper left')

ax.grid(linestyle='--', alpha=0.6)

plt.tight_layout()
plt.savefig('error_growth_curve.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ 已生成：字体20px，原坐标轴刻度数量不变，曲线平滑")