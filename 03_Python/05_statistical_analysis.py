
import pandas as pd
from scipy import stats

files = {
    "Baseline": "Baseline_Model_v2_rpt.xlsm",
    "Scenario 1": "Scenario_01_v2_rpt.xlsm",
    "Scenario 2": "Scenario_02_v2_rpt.xlsm",
    "Scenario 3": "Scenario_03_v2_rpt.xlsm"
}

results = []

for scenario, file in files.items():

    df = pd.read_excel(file, sheet_name="CounterStatsByRep")

    good = df[df["Name"] == "Good_Count"]["RecordedValue"]

    n = len(good)
    mean = good.mean()
    std = good.std()

    half_width = stats.t.ppf(0.975, n - 1) * std / (n ** 0.5)

    results.append({
        "Scenario": scenario,
        "Replications": n,
        "Mean": mean,
        "Std": std,
        "Half Width": half_width,
        "Lower CI": mean - half_width,
        "Upper CI": mean + half_width
    })

summary = pd.DataFrame(results)

print(summary.round(4).to_string(index=False))

summary.to_csv("confidence_intervals.csv", index=False)


from itertools import combinations

alpha = 0.05
m = len(summary)

critical_t = stats.t.ppf(
    1 - alpha / (2 * m),
    summary["Replications"] - 1
)

adjusted_hw = (
    critical_t * summary["Std"]
    / summary["Replications"] ** 0.5
)

summary["Adjusted Lower"] = summary["Mean"] - adjusted_hw
summary["Adjusted Upper"] = summary["Mean"] + adjusted_hw

comparisons = []

for i, j in combinations(range(m), 2):

    a = summary.iloc[i]
    b = summary.iloc[j]

    difference = b["Mean"] - a["Mean"]

    lower = b["Adjusted Lower"] - a["Adjusted Upper"]
    upper = b["Adjusted Upper"] - a["Adjusted Lower"]

    significant = lower > 0 or upper < 0

    comparisons.append({
        "Comparison": b["Scenario"] + " vs " + a["Scenario"],
        "Difference": difference,
        "Lower": lower,
        "Upper": upper,
        "Significant": significant
    })

comparison = pd.DataFrame(comparisons)

print("\nStatistical Comparison")
print(comparison.round(4).to_string(index=False))

comparison.to_csv("statistical_comparison.csv", index=False)
