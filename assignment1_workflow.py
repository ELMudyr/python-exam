import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch


def draw_box(ax, cx, cy, w, h, text, fontsize=8.5):
    """Draw a rectangle with a drop-shadow effect and centred text."""
    # shadow
    shadow = mpatches.FancyBboxPatch(
        (cx - w / 2 + 0.06, cy - h / 2 - 0.06), w, h,
        boxstyle="square,pad=0",
        linewidth=0, facecolor='#bbbbbb', zorder=1
    )
    ax.add_patch(shadow)
    # box container
    box = mpatches.FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle="square,pad=0",
        linewidth=1.2, edgecolor='black', facecolor='white', zorder=2
    )
    ax.add_patch(box)
    ax.text(cx, cy, text, ha='center', va='center',
            fontsize=fontsize, zorder=3, linespacing=1.3)


def arrow(ax, x1, y1, x2, y2):
    """Draw a thin black arrow from (x1,y1) to (x2,y2)."""
    ax.annotate(
        '', xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle='->', color='black', lw=1.3),
        zorder=4
    )


fig, ax = plt.subplots(figsize=(13, 8.5))
ax.set_xlim(0, 13)
ax.set_ylim(0, 8.5)
ax.axis('off')


BW, BH = 3.2, 0.75        
COL = [1.7, 6.5, 11.3]    
ROW = [7.4, 5.3, 3.2, 1.1]  

labels = {
    (0, 0): 'Sample collection',
    (0, 1): 'Sample preparation',
    (0, 2): 'Data acquisition',
    (1, 0): 'Data interpretation',
    (1, 1): 'Statistical analysis',
    (1, 2): 'Data preprocessing',
    (2, 0): 'Bioinformatics',
    (2, 1): 'Candidate biomarkers',
    (2, 2): 'Biomarker biological\njustification',
    (3, 0): 'Clinical implementation',
    (3, 2): 'Biomarker validation',
}

for (r, c), text in labels.items():
    draw_box(ax, COL[c], ROW[r], BW, BH, text)


arrow(ax, COL[0] + BW / 2, ROW[0], COL[1] - BW / 2, ROW[0])
arrow(ax, COL[1] + BW / 2, ROW[0], COL[2] - BW / 2, ROW[0])


arrow(ax, COL[2] - BW / 2, ROW[1], COL[1] + BW / 2, ROW[1])
arrow(ax, COL[1] - BW / 2, ROW[1], COL[0] + BW / 2, ROW[1])

arrow(ax, COL[0] + BW / 2, ROW[2], COL[1] - BW / 2, ROW[2])
arrow(ax, COL[1] + BW / 2, ROW[2], COL[2] - BW / 2, ROW[2])

arrow(ax, COL[2] - BW / 2, ROW[3], COL[0] + BW / 2, ROW[3])


arrow(ax, COL[2], ROW[0] - BH / 2, COL[2], ROW[1] + BH / 2)


arrow(ax, COL[0], ROW[1] - BH / 2, COL[0], ROW[2] + BH / 2)


arrow(ax, COL[2], ROW[2] - BH / 2, COL[2], ROW[3] + BH / 2)


ax.text(0.5, 0.02,
        'Fig. 1  Workflow of a metabolomics-based metabolite biomarker discovery project',
        transform=ax.transAxes, ha='center', va='bottom', fontsize=9,
        style='italic')

plt.tight_layout()
out = r'.\workflow_chart.png'
plt.savefig(out, dpi=150, bbox_inches='tight')
print(f'Saved: {out}')
plt.show()
