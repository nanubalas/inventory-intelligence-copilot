from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data" / "raw"


def load_csv(filename: str) -> pd.DataFrame:
    path = DATA_DIR / filename
    return pd.read_csv(path)


def load_all_data() -> dict[str, pd.DataFrame]:
    return {
        "products": load_csv("products.csv"),
        "sales_daily": load_csv("sales_daily.csv"),
        "inventory_snapshot": load_csv("inventory_snapshot.csv"),
        "purchase_orders": load_csv("purchase_orders.csv"),
        "suppliers": load_csv("suppliers.csv"),
    }


if __name__ == "__main__":
    data = load_all_data()
    for name, df in data.items():
        print(f"{name}: {df.shape}")
