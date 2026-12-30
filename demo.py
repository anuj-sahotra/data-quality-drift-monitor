import pandas as pd
from src.data_checks import missing_value_report, duplicate_row_report

csv_path = "data/sample_orders.csv"
sample_data = pd.read_csv(csv_path)

print(sample_data)
print(f"\n Missing values report : {missing_value_report(sample_data)}")

print(f"\nDuplicate row count : {duplicate_row_report(sample_data)}")