from pathlib import Path
import pandas as pd

def load_sales_data(data_path: str | None = None) -> pd.DataFrame:
    """
    Loads the sales CSV into a DataFrame.
    If data_path is not provided, loads from ../data/sales_data.csv
    """
    if data_path is None:
        base_dir = Path(__file__).resolve().parent.parent  # project root
        data_path = base_dir / "data" / "sales_data.csv"
    else:
        data_path = Path(data_path)

    df = pd.read_csv(data_path)
    return df
