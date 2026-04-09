import pandas as pd


def build_daily_sales_metrics(sales_df: pd.DataFrame) -> pd.DataFrame:
    sales_df = sales_df.copy()
    sales_df["date"] = pd.to_datetime(sales_df["date"])

    metrics = (
        sales_df.groupby("sku", as_index=False)
        .agg(
            avg_daily_sales=("units_sold", "mean"),
            total_units_sold=("units_sold", "sum"),
            total_revenue=("revenue", "sum"),
        )
    )

    metrics["forecast_7d"] = (metrics["avg_daily_sales"] * 7).round(0)
    metrics["forecast_14d"] = (metrics["avg_daily_sales"] * 14).round(0)
    metrics["forecast_30d"] = (metrics["avg_daily_sales"] * 30).round(0)

    return metrics
