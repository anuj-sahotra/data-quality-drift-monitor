import pandas as pd
from src.data_checks import numeric_drift_report

baseline_data = pd.read_csv("data/baseline_orders.csv")
new_data = pd.read_csv("data/new_orders.csv")

report = numeric_drift_report(baseline_data, new_data, "order_amount")


print(f"Baseline average: {report['baseline_average']:.2f}")
print(f"New data average: {report['new_average']:.2f}")
print(f"Change: {report['change_percent']:.2f}%")

if report["possible_drift"]:
    print("Warning: Possible drift detected.")
else:
    print("No significant drift detected.")