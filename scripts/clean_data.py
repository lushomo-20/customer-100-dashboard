import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data" / "customers-100.csv"
CLEAN_PATH = BASE_DIR / "data" / "customers-100-cleaned.csv"
CHART_PATH = BASE_DIR / "outputs" / "customers-by-country.png"


def clean_customers() -> pd.DataFrame:
    df = pd.read_csv(RAW_PATH)
    df = df.fillna(0)

    if "Subscription Date" in df.columns:
        df["Subscription Date"] = pd.to_datetime(df["Subscription Date"], errors="coerce")

    df.to_csv(CLEAN_PATH, index=False)
    return df


def create_country_chart(df: pd.DataFrame) -> None:
    country_counts = df["Country"].value_counts().head(12).sort_values()

    plt.figure(figsize=(10, 6))
    country_counts.plot(kind="barh", color="#2f80ed")
    plt.title("Top Customer Countries")
    plt.xlabel("Customers")
    plt.ylabel("Country")
    plt.tight_layout()
    plt.savefig(CHART_PATH, dpi=150)
    plt.close()


if __name__ == "__main__":
    customers = clean_customers()
    create_country_chart(customers)
    print(f"Cleaned data saved to {CLEAN_PATH}")
    print(f"Chart saved to {CHART_PATH}")
