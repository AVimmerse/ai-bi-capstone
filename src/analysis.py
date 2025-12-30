from data_loader import load_sales_data

def summarise_sales(df=None):
    if df is None:
        df = load_sales_data()

    revenue_col = "Revenue" if "Revenue" in df.columns else "Sales" if "Sales" in df.columns else None
    region_col = "Region" if "Region" in df.columns else None

    total_revenue = float(df[revenue_col].sum()) if revenue_col else None
    avg_revenue = float(df[revenue_col].mean()) if revenue_col else None
    total_orders = int(len(df))

    top_region = None
    if region_col:
        mode_vals = df[region_col].mode()
        top_region = mode_vals.iloc[0] if len(mode_vals) else None

    return {
        "total_revenue": total_revenue,
        "average_revenue": avg_revenue,
        "total_orders": total_orders,
        "top_region": top_region,
        "columns": list(df.columns),
    }

def summary_to_dict(summary):
    return dict(summary)
