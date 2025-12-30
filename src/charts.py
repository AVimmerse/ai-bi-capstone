from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)

def plot_sales_by_region(df: pd.DataFrame, out_dir: Path) -> Path:
    # Sales column name in your CSV is "Sales"
    if "Region" not in df.columns or "Sales" not in df.columns:
        raise ValueError("Expected columns: Region, Sales")

    out_path = out_dir / "sales_by_region.png"

    grouped = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

    plt.figure()
    grouped.plot(kind="bar")
    plt.title("Total Sales by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig(out_path, dpi=200)
    plt.close()

    return out_path

def plot_sales_over_time(df: pd.DataFrame, out_dir: Path) -> Path:
    if "Date" not in df.columns or "Sales" not in df.columns:
        raise ValueError("Expected columns: Date, Sales")

    out_path = out_dir / "sales_over_time.png"

    tmp = df.copy()
    tmp["Date"] = pd.to_datetime(tmp["Date"], errors="coerce")
    tmp = tmp.dropna(subset=["Date"])
    tmp = tmp.sort_values("Date")

    daily = tmp.groupby(tmp["Date"].dt.to_period("M"))["Sales"].sum()
    daily.index = daily.index.astype(str)

    plt.figure()
    daily.plot(kind="line", marker="o")
    plt.title("Sales Over Time (Monthly)")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(out_path, dpi=200)
    plt.close()

    return out_path

def generate_all_charts(df: pd.DataFrame) -> list[Path]:
    project_root = Path(__file__).resolve().parents[1]
    out_dir = project_root / "screenshots"
    ensure_dir(out_dir)

    paths = []
    paths.append(plot_sales_by_region(df, out_dir))
    paths.append(plot_sales_over_time(df, out_dir))
    return paths
