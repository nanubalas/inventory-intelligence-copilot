import numpy as np
import pandas as pd


def calculate_inventory_risk(
    inventory_df: pd.DataFrame,
    sales_metrics_df: pd.DataFrame,
    products_df: pd.DataFrame,
) -> pd.DataFrame:
    df = inventory_df.merge(
        sales_metrics_df[
            [
                "sku",
                "avg_daily_sales",
                "forecast_7d",
                "forecast_14d",
                "forecast_30d",
            ]
        ],
        on="sku",
        how="left",
    )

    df = df.merge(
        products_df[["sku", "product_name", "lead_time_days"]],
        on="sku",
        how="left",
    )

    df["avg_daily_sales"] = df["avg_daily_sales"].fillna(0.1)
    for col in ["forecast_7d", "forecast_14d", "forecast_30d"]:
        df[col] = df[col].fillna(0)

    df["available_stock"] = df["on_hand_qty"] - df["reserved_qty"]

    df["days_of_cover"] = np.where(
        df["avg_daily_sales"] > 0,
        df["available_stock"] / df["avg_daily_sales"],
        999,
    )

    df["reorder_point"] = (df["avg_daily_sales"] * df["lead_time_days"]).round(0)

    df["stockout_risk"] = np.where(
        df["days_of_cover"] < df["lead_time_days"],
        "High",
        "Low",
    )

    df["overstock_flag"] = np.where(
        df["available_stock"] > (df["forecast_30d"] * 1.5),
        "Yes",
        "No",
    )

    df["replenishment_priority"] = np.select(
        [
            df["stockout_risk"] == "High",
            (df["stockout_risk"] == "Low") & (df["days_of_cover"] < (df["lead_time_days"] * 1.5)),
        ],
        ["Urgent", "Review Soon"],
        default="Monitor",
    )

    return df[
        [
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
        ]
    ]
