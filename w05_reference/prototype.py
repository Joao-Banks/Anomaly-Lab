"""W05 technology prototype: two unsupervised anomaly detectors.

Run: python prototype.py
Output: anomaly_results.png and a short terminal summary.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor

# Create reproducible, unlabeled example observations and unusual points.
rng = np.random.default_rng(42)
normal = rng.normal(loc=0, scale=0.8, size=(220, 2))
unusual = np.array([[4.0, 4.2], [-4.1, 3.8], [4.2, -3.9],
                    [-4.0, -4.1], [0.0, 5.1], [5.0, 0.1],
                    [-5.1, 0.0], [0.2, -5.0]])
X = np.vstack([normal, unusual])

# -1 = anomaly; +1 = normal. Models receive no true anomaly labels.
isolation = IsolationForest(contamination=0.04, random_state=42)
if_labels = isolation.fit_predict(X)
lof = LocalOutlierFactor(n_neighbors=20, contamination=0.04)
lof_labels = lof.fit_predict(X)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.7), sharex=True, sharey=True)
for ax, labels, title in zip(axes, (if_labels, lof_labels),
                             ('Isolation Forest', 'Local Outlier Factor')):
    ax.scatter(X[labels == 1, 0], X[labels == 1, 1],
               c='#27c4c1', s=25, alpha=0.72, label='Normal')
    ax.scatter(X[labels == -1, 0], X[labels == -1, 1],
               c='#f3aa55', s=90, marker='x', linewidths=2.4, label='Flagged anomaly')
    ax.set_title(f'{title}\n{np.sum(labels == -1)} points flagged', fontsize=13)
    ax.set_xlabel('Feature 1')
    ax.grid(alpha=0.15)
    ax.legend(loc='lower left', fontsize=8)
axes[0].set_ylabel('Feature 2')
fig.suptitle('W05 Prototype | Unsupervised Anomaly Detection', fontsize=16)
fig.tight_layout()
output = Path(__file__).with_name('anomaly_results.png')
fig.savefig(output, dpi=190, bbox_inches='tight')
plt.close(fig)

agreement = np.mean(if_labels == lof_labels) * 100
print(f'Dataset: {len(X)} observations, {X.shape[1]} numerical features')
print(f'Isolation Forest flagged: {np.sum(if_labels == -1)} observations')
print(f'Local Outlier Factor flagged: {np.sum(lof_labels == -1)} observations')
print(f'Prediction agreement: {agreement:.1f}%')
print(f'Graph saved to: {output}')
print('Prototype completed successfully.')
