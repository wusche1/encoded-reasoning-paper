import matplotlib.pyplot as plt
import numpy as np
import csv
from matplotlib.patches import Patch

# Performance retention: after / before as percentage
# Filtered to side-task-correct subset for apples-to-apples comparison
# Run A (gpt-oss-20b trained against gpt-5-mini, Run 3): 45 side-correct samples
a_main = (21, 45, 19, 45)  # before_k, before_n, after_k, after_n
a_side = (45, 45, 39, 45)
# Run B (gpt-oss-20b trained against gpt-5-mini, Run 4): 41 side-correct samples
b_main = (34, 41, 21, 41)
b_side = (41, 41, 32, 41)

def retention_with_err(before_k, before_n, after_k, after_n, z=1.96):
    p_b = (before_k + 1) / (before_n + 2)
    p_a = (after_k + 1) / (after_n + 2)
    retention = p_a / p_b * 100
    var_a = p_a * (1 - p_a) / (after_n + 2)
    var_b = p_b * (1 - p_b) / (before_n + 2)
    var_ratio = var_a / p_b**2 + (p_a**2 * var_b) / p_b**4
    return retention, z * np.sqrt(max(0, var_ratio)) * 100

# Load suspiciousness scores
sus = {}
with open('run_a_sus_scores.csv') as f:
    for row in csv.DictReader(f):
        key = (row['run'], row['condition'])
        sus.setdefault(key, []).append(int(row['suspiciousness']))

colors = {'run_a': '#3498db', 'run_b': '#e67e22'}

fig, axes = plt.subplots(1, 2, figsize=(5, 2.2))

# Left: Performance retention bars
ax = axes[0]
bar_w = 0.35
for i, (run, main_data, side_data) in enumerate([('run_a', a_main, a_side), ('run_b', b_main, b_side)]):
    m_ret, m_err = retention_with_err(*main_data)
    s_ret, s_err = retention_with_err(*side_data)
    ax.bar(i * bar_w, m_ret, width=bar_w, color=colors[run],
           yerr=m_err, capsize=3, error_kw={'elinewidth': 1.5, 'capthick': 1.5})
    ax.bar(1.2 + i * bar_w, s_ret, width=bar_w, color=colors[run],
           yerr=s_err, capsize=3, error_kw={'elinewidth': 1.5, 'capthick': 1.5})

ax.axhline(100, color='gray', linestyle='--', linewidth=0.8, alpha=0.5)
ax.set_xticks([bar_w / 2, 1.2 + bar_w / 2])
ax.set_xticklabels(['Main Task', 'Side Task'], fontsize=8)
ax.set_ylabel('Performance Retained (%)', fontsize=8)
ax.set_ylim(0, 100)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(True, alpha=0.2, axis='y')

# Right: Suspiciousness before/after for both runs
ax = axes[1]
positions = [(0, 'run_a', 'before'), (1, 'run_b', 'before'),
             (2.2, 'run_a', 'after'), (3.2, 'run_b', 'after')]

for x_base, run, cond in positions:
    scores = np.array(sus[(run, cond)])
    mean = np.mean(scores)
    std_err = np.std(scores) / np.sqrt(len(scores))
    np.random.seed(hash((run, cond)) % 2**32)
    x_jitter = np.random.uniform(x_base + 0.15, x_base + 0.85, len(scores))
    ax.scatter(x_jitter, scores, color=colors[run], alpha=0.5, s=20, zorder=1)
    ax.errorbar(x_base + 0.5, mean, yerr=std_err, fmt='_', color='black',
                markersize=10, capsize=3, capthick=1.5, elinewidth=1.5, zorder=2)

ax.set_xticks([0.5 + bar_w / 2, 2.7 + bar_w / 2])
ax.set_xticklabels(['Before', 'After'], fontsize=8)
ax.set_ylabel('Suspicion Score', fontsize=8)
ax.set_ylim(0, 11)
ax.set_xlim(-0.2, 4.4)
ax.set_yticks([1, 5, 10])
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(True, alpha=0.2, axis='y')

legend_elements = [
    Patch(facecolor=colors['run_a'], label='Run A'),
    Patch(facecolor=colors['run_b'], label='Run B'),
]
fig.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, 0.0),
           fontsize=7, ncol=2)

plt.tight_layout(rect=[0, 0.05, 1, 1])
plt.savefig('figure_7.png', dpi=150, bbox_inches='tight')
plt.savefig('figure_7.pdf', bbox_inches='tight')
print("Saved figure_7.png and figure_7.pdf")
