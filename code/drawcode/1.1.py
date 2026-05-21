import matplotlib.pyplot as plt

# 确保中文字体正常显示
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 1. 行业标准背景数据
years = ['1990s', '2000s', '2010s', '2020s(至今)']
disaster_frequency = [210, 352, 412, 485]  
economic_losses = [450, 890, 1420, 1980]   

# 🚀 核心改动 1：缩小画布尺寸，让字体在图中的相对占比“产生巨变”
fig, ax1 = plt.subplots(figsize=(8.5, 5.2), dpi=300)

# 2. 绘制左轴：灾害发生频次（柱状图）
color = '#cc1111'
ax1.set_xlabel('历史统计年代划分', fontsize=18, weight='bold', labelpad=12)
ax1.set_ylabel('灾害年均发生频次 (次)', color=color, fontsize=18, weight='bold', labelpad=12)
bars = ax1.bar(years, disaster_frequency, color=color, alpha=0.45, width=0.38, label='灾害发生频次')

# 🚀 核心改动 2：轴上数字刻度直接飙到 15-16pt
ax1.tick_params(axis='y', labelcolor=color, labelsize=15)
ax1.tick_params(axis='x', labelsize=16) 

# 3. 绘制右轴：经济损失趋势（折线图）
ax2 = ax1.twinx()  
color = '#114499'
ax2.set_ylabel('年均直接经济损失 (亿美元)', color=color, fontsize=18, weight='bold', labelpad=12)
line = ax2.plot(years, economic_losses, color=color, marker='s', linewidth=4, markersize=11, label='经济损失趋势')
ax2.tick_params(axis='y', labelcolor=color, labelsize=15)

# 4. 全局大网格与去噪（删除了原本冗余的内部总标题）
ax1.grid(linestyle=':', alpha=0.6, linewidth=1.0)

plt.tight_layout()
# 保存为全新名字
plt.savefig('global_disaster_background.png', bbox_inches='tight')
print("图 1.1 超巨字号无顶标题版生成成功！")
plt.show()