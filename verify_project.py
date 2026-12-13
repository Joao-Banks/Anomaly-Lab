"""Small repeatable verification script to show in the final presentation."""
from pathlib import Path

from anomaly_core import analyze, read_csv_bytes, comparison_frame, results_csv

base = Path(__file__).resolve().parent
path = base / 'data' / 'demo_228.csv'
frame = read_csv_bytes(path.read_bytes(), path.name)
result = analyze(frame, ['Feature 1', 'Feature 2'])
assert len(result.records) == 228
assert len(results_csv(result)) > 0
print('\nCSE 499 - Anomaly Lab | Core verification')
print('-' * 44)
print(f'Input records:      {len(frame)}')
print(f'Selected features:  {", ".join(result.features)}')
print(f'IF flagged rows:    {result.if_flagged}')
print(f'LOF flagged rows:   {result.lof_flagged}')
print(f'Model agreement:    {result.agreement_percent:.1f}% (NOT accuracy)')
print('\nComparison:')
print(comparison_frame(result).to_string(index=False))
print('\nPASS - Engine executes and returns all 228 row-level results.')
