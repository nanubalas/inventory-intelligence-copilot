import pandas as pd


def summarize_question(question: str, risk_df: pd.DataFrame) -> str:
    q = question.lower().strip()

    if "stockout" in q or "risk" in q:
        high_risk = risk_df[risk_df["stockout_risk"] == "High"].sort_values("days_of_cover")
        if high_risk.empty:
            return "No high-risk SKUs were identified based on the current inventory position."
        top_items = high_risk.head(5)
        bullets = []
        for _, row in top_items.iterrows():
            bullets.append(
                f"{row['sku']} ({row['product_name']}) has {row['days_of_cover']:.1f} days of cover versus a {row['lead_time_days']} day lead time."
            )
        return "Top stockout risks:\n- " + "\n- ".join(bullets)

    if "overstock" in q:
        overstock = risk_df[risk_df["overstock_flag"] == "Yes"].sort_values("available_stock", ascending=False)
        if overstock.empty:
            return "No material overstock items were identified in the current snapshot."
        top_items = overstock.head(5)
        bullets = [
            f"{row['sku']} ({row['product_name']}) has {int(row['available_stock'])} units available against a 30-day forecast of {int(row['forecast_30d'])}."
            for _, row in top_items.iterrows()
        ]
        return "Top overstock items:\n- " + "\n- ".join(bullets)

    if "replenish" in q or "reorder" in q:
        urgent = risk_df[risk_df["replenishment_priority"].isin(["Urgent", "Review Soon"])].sort_values("days_of_cover")
        if urgent.empty:
            return "No urgent replenishment actions were identified."
        top_items = urgent.head(5)
        bullets = [
            f"{row['sku']} ({row['product_name']}) is marked as {row['replenishment_priority']} with {row['days_of_cover']:.1f} days of cover."
            for _, row in top_items.iterrows()
        ]
        return "Top replenishment actions:\n- " + "\n- ".join(bullets)

    return (
        "This prototype currently supports questions about stockout risk, overstock exposure, "
        "and replenishment priorities."
    )
