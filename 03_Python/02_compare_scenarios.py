
import pandas as pd

files = {
    "Baseline": "Baseline_Model_v2_rpt.xlsm",
    "Scenario 1": "Scenario_01_v2_rpt.xlsm",
    "Scenario 2": "Scenario_02_v2_rpt.xlsm",
    "Scenario 3": "Scenario_03_v2_rpt.xlsm"
}

results = []

for scenario, file in files.items():

    df = pd.read_excel(
        file,
        sheet_name="CounterStatsByRep"
    )

    result = df.pivot(
        index="Replication",
        columns="Name",
        values="RecordedValue"
    )

    results.append({
        "Scenario": scenario,
        "Good Products": result["Good_Count"].mean(),
        "Defective Products": result["Defect_Count"].mean()
    })

summary = pd.DataFrame(results)

print(summary.round(2).to_string(index=False))

# Calculate total output
summary["Total Output"] = (
    summary["Good Products"] + summary["Defective Products"]
)

# Calculate yield
summary["Yield (%)"] = (
    summary["Good Products"] / summary["Total Output"] * 100
)

# Calculate productivity improvement
baseline = summary.loc[0, "Good Products"]

summary["Improvement (%)"] = (
    (summary["Good Products"] - baseline) / baseline * 100
)

print("\nKPI Analysis")
print(summary.round(2).to_string(index=False))

# Save KPI results
summary.to_csv(
    "scenario_summary.csv",
    index=False
)

print("\nCSV file saved successfully.")

import matplotlib.pyplot as plt

plt.figure(figsize=(9, 5))

bars = plt.bar(
    summary["Scenario"],
    summary["Good Products"],
    color=["gray", "steelblue", "seagreen", "steelblue"]
)

plt.bar_label(bars, fmt="%.2f", padding=3)

plt.title("Daily Good Product Output")
plt.ylabel("Products per Day")
plt.ylim(0, summary["Good Products"].max() * 1.15)

plt.tight_layout()
plt.savefig("production_comparison.png", dpi=300)
plt.show()