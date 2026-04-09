from pathlib import Path

from src.ingestion.load_data import load_all_data
from src.transformation.build_metrics import build_daily_sales_metrics
from src.logic.inventory_rules import calculate_inventory_risk


ROOT_DIR = Path(__file__).resolve().parent
PROCESSED_DIR = ROOT_DIR / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    data = load_all_data()
    sales_metrics = build_daily_sales_metrics(data["sales_daily"])
    risk_df = calculate_inventory_risk(
        data["inventory_snapshot"],
        sales_metrics,
        data["products"],
    )

    sales_metrics.to_csv(PROCESSED_DIR / "daily_sku_metrics.csv", index=False)
    risk_df.to_csv(PROCESSED_DIR / "inventory_risk_output.csv", index=False)
    print("Processed files written to data/processed/")


if __name__ == "__main__":
    main()
