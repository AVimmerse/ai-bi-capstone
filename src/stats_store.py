import pandas as pd
import numpy as np

def build_stats_store(df: pd.DataFrame) -> dict:
    """
    Return a dict of named insights.
    You will adapt column names once you see the dataset.
    """
    store = {}

    # Example assumptions (rename once you inspect your columns)
    # date_col = "OrderDate"
    # sales_col = "Sales"
    # product_col = "Product"
    # region_col = "Region"
    # customer_age_col = "Age"
    # gender_col = "Gender"

    store["schema"] = {
        "columns": list(df.columns),
        "dtypes": {c: str(df[c].dtype) for c in df.columns},
        "row_count": len(df),
    }

    # Basic numeric stats
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if numeric_cols:
        desc = df[numeric_cols].describe().T
        store["numeric_summary_table"] = desc
        store["numeric_summary_text"] = desc.to_string()

        med = df[numeric_cols].median(numeric_only=True)
        std = df[numeric_cols].std(numeric_only=True)
        store["median_text"] = med.to_string()
        store["std_text"] = std.to_string()

    # You will add domain summaries once you know the dataset columns:
    # - sales by time period
    # - product and regional analysis
    # - customer segmentation
    return store
