from src.ingestion.load_data import load_all_data
from src.transformation.build_metrics import build_daily_sales_metrics
from src.logic.inventory_rules import calculate_inventory_risk


def test_calculate_inventory_risk_returns_expected_columns():
    data = load_all_data()
    sales_metrics = build_daily_sales_metrics(data["sales_daily"])
    risk_df = calculate_inventory_risk(
        data["inventory_snapshot"],
        sales_metrics,
        data["products"],
    )

    expected_columns = {
        "sku",
        "product_name",
        "warehouse",
        "available_stock",
        "avg_daily_sales",
        "forecast_7d",
        "forecast_14d",
        "forecast_30d",
        "days_of_cover",
        "lead_time_days",
        "reorder_point",
        "stockout_risk",
        "overstock_flag",
        "replenishment_priority",
    }

    assert expected_columns.issubset(set(risk_df.columns))
