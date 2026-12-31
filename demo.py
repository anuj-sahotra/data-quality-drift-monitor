import pandas as pd
from src.data_checks import (
    missing_value_report, 
    duplicate_row_report,
    validate_required_columns,
    validate_numeric_columns,
)
try:
    csv_path = "data/sample_orders.csv"
    sample_data = pd.read_csv(csv_path)

    required_columns = ["name", "order_amount"]
    validate_required_columns(sample_data, required_columns)

    column = ["order_amount"]
    validate_numeric_columns(sample_data, column)

    print(sample_data)
    print(f"\n Missing values report : {missing_value_report(sample_data)}")

    print(f"\nDuplicate row count : {duplicate_row_report(sample_data)}")
except FileNotFoundError:
    print(f"Error : CSV file not foud: {csv_path}")

except ValueError as error:
    print(f"Error : {error}")