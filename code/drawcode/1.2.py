import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

milestones = [
    '传统动力学\n(NWP模式)', 
    '国外早期AI\n(MetNet基线)', 
    '国内气象大模型\n(Pangu等)', 
    '本文网络\n(VariableEncoder)'
]
accuracy_score = [62, 74, 88, 92]  
param_scale = [100, 20, 80, 5]     

# 🚀 核心改动 1：缩紧画布，逼迫文字变大
fig, ax1 = plt.subplots(figsize=(9.5, 5.5), dpi=300)

# 2. 绘制精度得分（折线图）
color = '#117733'
ax1.set_ylabel('全球要素外推精度得分 (ACC %)', color=color, fontsize=18, weight='bold', labelpad=12)
ax1.plot(milestones, accuracy_score, color=color, marker='o', linewidth=4, markersize=13, linestyle='-')
ax1.tick_params(axis='y', labelcolor=color, labelsize=15)
ax1.tick_params(axis='x', labelsize=14, rotation=0) # 模型标签字号放大
ax1.set_ylim(50, 100)

# 3. 绘制算力开销（柱状图）
ax2 = ax1.twinx()
color = '#882255'
ax2.set_ylabel('模型能耗与前向图硬件开销指标', color=color, fontsize=18, weight='bold', labelpad=12)
ax2.bar(milestones, param_scale, color=color, alpha=0.25, width=0.3)
ax2.tick_params(axis='y', labelcolor=color, labelsize=15)
ax2.set_ylim(0, 120)

ax1.grid(linestyle=':', alpha=0.6, linewidth=1.0)

plt.tight_layout()
# 保存为全新名字
plt.savefig('meteorological_paradigm_evolution.png', bbox_inches='tight')
print("图 1.2 超巨字号演进图生成成功！")
plt.show()