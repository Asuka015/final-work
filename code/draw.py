import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
fig, ax = plt.subplots(figsize=(22, 18), dpi=300)  # 画布更大，确保空间充足

c_in = '#a1c4fd'
c_layer1 = '#ff9a9e'
c_layer2 = '#fecfef'
c_layer3 = '#c2fed3'

def draw_layer_block(ax, x, y, w, h, title, sub_labels, dim_str, color):
    """绘制隐层，确保内部子算子不被遮挡"""
    # 外层虚框
    rect_out = patches.Rectangle((x, y), w, h, linewidth=2, edgecolor='#666666',
                                 linestyle='--', facecolor='#f9f9f9', zorder=1)
    ax.add_patch(rect_out)
    # 顶部标题（与内框保持距离）
    ax.text(x + w/2, y + h - 0.5, title, ha='center', va='center', fontsize=28, fontweight='bold', zorder=2)

    # 底部维度说明
    ax.text(x + w/2, y + 0.8, dim_str, ha='center', va='center', fontsize=24,
            fontfamily='monospace', fontweight='bold', color='#333333', zorder=2)

    # 内部子算子区域：从 y + 1.0 到 y + h - 1.2 之间均匀分布
    top_inner = y + h - 1.0
    bottom_inner = y + 1.2
    inner_height = top_inner - bottom_inner
    box_h = inner_height / len(sub_labels)  # 每个子框的高度
    for i, label in enumerate(sub_labels):
        box_y = top_inner - (i + 1) * box_h
        rect_in = patches.Rectangle((x + 0.3, box_y), w - 0.6, box_h - 0.15,
                                    linewidth=1.5, edgecolor='#333333', facecolor=color, zorder=3)
        ax.add_patch(rect_in)
        # 文字垂直居中（使用'center'，但需要微调偏移）
        ax.text(x + w/2, box_y + (box_h - 0.15)/2, label,
                ha='center', va='center', fontsize=24, zorder=4)
        # 子框之间的小箭头
        if i < len(sub_labels) - 1:
            ax.annotate("", xy=(x + w/2, box_y - 0.05), xytext=(x + w/2, box_y + 0.05),
                        arrowprops=dict(arrowstyle="->", lw=1.5, color="#666666"))

def draw_arrow(ax, x1, y1, x2, y2):
    x_mid = x1 + (x2 - x1) * 0.4
    path_x = [x1, x_mid, x_mid, x2]
    path_y = [y1, y1, y2, y2]
    ax.plot(path_x, path_y, color="#444444", lw=2, zorder=2)
    ax.annotate("", xy=(x2, y2), xytext=(path_x[-2], path_y[-2]),
                arrowprops=dict(arrowstyle="->", lw=2, color="#444444"))

# ========== 输入层 ==========
rect_in = patches.Rectangle((0.8, 3.5), 2.8, 5.5, linewidth=2, edgecolor='#333333', facecolor=c_in, zorder=3)
ax.add_patch(rect_in)
ax.text(2.2, 6.8, "多时效高维\n输入气象张量\n(Input)", ha='center', va='center', fontsize=28, fontweight='bold', zorder=4)
ax.text(2.2, 4.3, "[B, 120, 32, 64]", ha='center', va='center', fontsize=24, fontfamily='monospace', fontweight='bold', zorder=4)

# ========== 第一隐层（高度增加，内部子框间距变大）==========
draw_layer_block(ax, x=4.8, y=2.0, w=3.5, h=9.0,
                 title="第一隐层 (通道压缩)",
                 sub_labels=["经度周期填充\nPeriodic Pad", "5×5 二维卷积\nConv2D (k=5)", "激活函数\nReLU"],
                 dim_str="[B, 64, 32, 64]", color=c_layer1)

# ========== 第二隐层 ==========
draw_layer_block(ax, x=9.5, y=2.0, w=3.5, h=9.0,
                 title="第二隐层 (特征流转)",
                 sub_labels=["经度周期填充\nPeriodic Pad", "3×3 二维卷积\nConv2D (k=3)", "激活函数\nReLU"],
                 dim_str="[B, 64, 32, 64]", color=c_layer2)

# ========== 第三隐层 ==========
draw_layer_block(ax, x=14.2, y=3.2, w=3.5, h=6.5,
                 title="第三隐层 (线性重构)",
                 sub_labels=["极地对侧镜像\nPolar Pad", "线性重构算子\nConv2D_Out (k=1)"],
                 dim_str="[B, 5, 32, 64]", color=c_layer3)

# ========== 箭头 ==========
draw_arrow(ax, 3.6, 6.3, 4.8, 7.5)   # 输入 -> 第一隐层
draw_arrow(ax, 8.3, 3.8, 9.5, 7.5)   # 第一隐层 -> 第二隐层
draw_arrow(ax, 13.0, 3.8, 14.2, 6.3) # 第二隐层 -> 第三隐层

# 坐标范围
ax.set_xlim(0, 19)
ax.set_ylim(-1, 12.5)
ax.axis('off')

plt.tight_layout()
plt.savefig('model_architecture_no_occlusion.png', dpi=300, bbox_inches='tight', pad_inches=0.2)
print("已生成无遮挡的架构图：model_architecture_no_occlusion.png")