from data_loader import load_sales_data
from charts import generate_all_charts

def main():
    df = load_sales_data()
    paths = generate_all_charts(df)
    print("Saved charts:")
    for p in paths:
        print(" -", p)

if __name__ == "__main__":
    main()
