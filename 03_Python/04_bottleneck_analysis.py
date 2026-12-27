
import pandas as pd

files = {
    "Baseline": "Baseline_Model_v2_rpt.xlsm",
    "Scenario 1": "Scenario_01_v2_rpt.xlsm",
    "Scenario 2": "Scenario_02_v2_rpt.xlsm",
    "Scenario 3": "Scenario_03_v2_rpt.xlsm"
}

results = []

for scenario, file in files.items():

    discrete = pd.read_excel(
        file,
        sheet_name="DiscreteTimeStatsByRep"
    )

    continuous = pd.read_excel(
        file,
        sheet_name="ContinuousTimeStatsByRep"
    )

    waiting = discrete[discrete["Type"] == "Waiting Time"]

    waiting = waiting.groupby("Name")["Average"].mean()

    utilization = continuous[
        continuous["Type"] == "Instantaneous Utilization"
    ]

    utilization = utilization.groupby("Name")["Average"].mean() * 100

    print("\n", scenario)

    print("\nWaiting Time (min)")
    print(waiting.round(4))

    print("\nUtilization (%)")
    print(utilization.round(2))

    bottleneck = waiting.idxmax()

    results.append({
        "Scenario": scenario,
        "Main Waiting Bottleneck": bottleneck,
        "Waiting Time": waiting.max()
    })

summary = pd.DataFrame(results)

print("\nBottleneck Summary")
print(summary.round(2).to_string(index=False))

summary.to_csv("bottleneck_summary.csv", index=False)

