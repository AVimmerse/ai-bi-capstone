from pathlib import Path
from data_loader import load_sales_data
from analysis import summarise_sales, summary_to_dict

if __name__ == "__main__":
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "sales_data.csv"

    df = load_sales_data(data_path)
    summary = summarise_sales(df)

    print("Loaded:", df.shape)
    print(summary_to_dict(summary))
