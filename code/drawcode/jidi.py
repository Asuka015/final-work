import matplotlib.pyplot as plt
import os
from matplotlib.patches import FancyBboxPatch

plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 画布尺寸适当增大，给下方说明框留空间
fig, ax = plt.subplots(figsize=(12, 9), dpi=200)

# 左侧：极线切片 A
ax.add_patch(FancyBboxPatch((0.05, 0.55), 0.32, 0.28,
                            boxstyle="round,pad=0.02", edgecolor='navy', facecolor='lightblue', linewidth=2.5))
ax.text(0.21, 0.69, "极线切片 A\n(北纬85°-90°,\n经度0°-40°E)", ha='center', va='center',
        fontsize=22, fontweight='bold', color='navy')

# 中间：平移箭头
ax.annotate("", xy=(0.48, 0.69), xytext=(0.42, 0.69),
            arrowprops=dict(arrowstyle="->", lw=3, color='green'))
ax.text(0.45, 0.75, "经度平移\n180°", ha='center', va='center', fontsize=20, color='green', weight='bold')

# 翻转箭头（橙色双向箭头）
ax.annotate("", xy=(0.55, 0.60), xytext=(0.55, 0.78),
            arrowprops=dict(arrowstyle="<->", lw=2.5, color='orange'))
ax.text(0.59, 0.69, "逆\n序\n翻\n转", ha='left', va='center', fontsize=20, color='orange', weight='bold',
        linespacing=1.2)

# 右侧：对侧镜像流 B
ax.add_patch(FancyBboxPatch((0.68, 0.55), 0.30, 0.28,
                            boxstyle="round,pad=0.02", edgecolor='darkred', facecolor='lightcoral', linewidth=2.5))
ax.text(0.83, 0.69, "对侧镜像流 B\n(北纬85°-90°,\n经度180°-220°E)", ha='center', va='center',
        fontsize=22, fontweight='bold', color='darkred')

# 北极点指示
ax.text(0.5, 0.92, "北极点 (90°N)", ha='center', va='center', fontsize=24,
        bbox=dict(facecolor='white', edgecolor='gray', boxstyle='round,pad=0.1'), fontweight='bold')

# ========= 下方说明框：更大、更宽、字体更大 =========
explanation = ("操作原理：北极圈附近的气流要素（极线切片 A）\n"
               "沿经度方向循环平移 180° 并执行空间逆序翻转后，\n"
               "准确映射至对侧经度区域（对侧镜像流 B），\n"
               "从而在球面上实现极地边界的无缝衔接，消除投影拉伸导致的数值断裂。")
# 创建一个更大的圆角框区域
ax.add_patch(FancyBboxPatch((0.1, 0.08), 0.80, 0.22,
                            boxstyle="round,pad=0.05", edgecolor='gray', facecolor='white', linewidth=1.5))
ax.text(0.5, 0.19, explanation, ha='center', va='center', fontsize=20,
        bbox=dict(facecolor='white', edgecolor='none', boxstyle='round,pad=0.1'))

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

# 不添加任何标题（已删除 set_title）

if not os.path.exists("picture"):
    os.makedirs("picture")
plt.tight_layout()
plt.savefig("picture/polar_flip_padding.png", dpi=200, bbox_inches='tight')
plt.close()

print("✅ 极地填充算子示意图已生成：无顶部标题，下方说明框更大，字体22/24/20px")