import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Hyeonbeom Kim | IE Projects",
    page_icon="📊",
    layout="wide"
)

root = Path(__file__).resolve().parent.parent

data = pd.read_csv(root / "scenario_summary.csv")
process = pd.read_csv(root / "process_summary.csv")

st.title("Hyeonbeom Kim | Industrial Engineering")

st.caption("University at Buffalo")

st.header("Manufacturing Process Optimization")

st.write(
    "Arena Simulation | Python | Statistical Analysis | Gurobi"
)

st.subheader("Production Comparison")

st.dataframe(data, hide_index=True)

st.bar_chart(
    data.set_index("Scenario")["Good Products"]
)

st.subheader("Process Performance")

st.dataframe(process, hide_index=True)

st.bar_chart(
    process.set_index("Scenario")["Waiting Time"]
)


st.divider()
st.header("Optimization Simulator")

st.sidebar.header("Cost Settings (KRW)")

unit_margin = st.sidebar.number_input(
    "Unit Contribution Margin", 0, 100000, 20000, step=1000
)

defect_cost = st.sidebar.number_input(
    "Defect Cost", 0, 50000, 5000, step=1000
)

wip_cost = st.sidebar.number_input(
    "Daily WIP Holding Cost", 0, 10000, 1000, step=100
)

s1 = st.sidebar.slider(
    "Scenario 1 Improvement Cost", 0, 300000, 150000, 10000
)

s2 = st.sidebar.slider(
    "Scenario 2 Improvement Cost", 0, 300000, 80000, 10000
)

s3 = st.sidebar.slider(
    "Scenario 3 Improvement Cost", 0, 300000, 130000, 10000
)

st.sidebar.header("Operational Constraints")

min_output = st.sidebar.slider(
    "Minimum Daily Total Output", 70, 110, 90
)

max_wait = st.sidebar.slider(
    "Maximum Waiting Time (min)", 1, 60, 15
)

df = data.merge(process, on="Scenario")

costs = {
    "Baseline": 0,
    "Scenario 1": s1,
    "Scenario 2": s2,
    "Scenario 3": s3
}

df["Improvement Cost"] = df["Scenario"].map(costs)

df["Net Contribution"] = (
    df["Good Products"] * unit_margin
    - df["Defective Products"] * defect_cost
    - df["WIP"] * wip_cost
    - df["Improvement Cost"]
)

df["Feasible"] = (
    (df["Total Output"] >= min_output) &
    (df["Waiting Time"] <= max_wait)
)

feasible = df[df["Feasible"]]

if not feasible.empty:

    best = feasible.loc[
        feasible["Net Contribution"].idxmax()
    ]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Optimal Scenario", best["Scenario"])

    col2.metric(
        "Daily Net Contribution",
        f'₩{best["Net Contribution"]:,.0f}'
    )

    col3.metric(
        "Good Products per Day",
        f'{best["Good Products"]:.2f}'
    )

    col4.metric(
        "Waiting Time",
        f'{best["Waiting Time"]:.2f} min'
    )

else:
    st.warning("No scenario satisfies the current constraints.")

st.dataframe(
    df[[
        "Scenario",
        "Good Products",
        "Total Output",
        "Waiting Time",
        "Net Contribution",
        "Feasible"
    ]].round(2),
    hide_index=True
)

st.bar_chart(
    df.set_index("Scenario")["Net Contribution"]
)

st.caption(
    "Based on simulated Arena data and hypothetical cost assumptions."
)
