from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import streamlit as st
from src.ingestion.load_data import load_all_data
from src.transformation.build_metrics import build_daily_sales_metrics
from src.logic.inventory_rules import calculate_inventory_risk
from src.llm.assistant import summarize_question

st.set_page_config(page_title="Inventory Intelligence Copilot", layout="wide")
st.title("Inventory Intelligence Copilot")

data = load_all_data()
sales_metrics = build_daily_sales_metrics(data["sales_daily"])
risk_df = calculate_inventory_risk(
    data["inventory_snapshot"],
    sales_metrics,
    data["products"],
)

st.subheader("Inventory Risk Output")
st.dataframe(risk_df, use_container_width=True)

question = st.text_input(
    "Ask a business question",
    placeholder="Which SKUs are at highest stockout risk?",
)

if question:
    answer = summarize_question(question, risk_df)
    st.subheader("Assistant Response")
    st.write(answer)
