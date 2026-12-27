
import pandas as pd

files = {
    "Baseline": "Baseline_Model_v2_rpt.xlsm",
    "Scenario 1": "Scenario_01_v2_rpt.xlsm",
    "Scenario 2": "Scenario_02_v2_rpt.xlsm",
    "Scenario 3": "Scenario_03_v2_rpt.xlsm"
}

def get_average(df, name, metric):

    selected = df[
        (df["Name"] == name) &
        (df["Type"] == metric)
    ]

    return selected["Average"].mean()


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

    total_time = get_average(discrete, "Raw Material", "Total Time")
    wait_time = get_average(discrete, "Raw Material", "Wait Time")
    va_time = get_average(discrete, "Raw Material", "VA Time")

    wip = get_average(continuous, "Raw Material", "WIP")

    pce = va_time / total_time * 100

    results.append({
        "Scenario": scenario,
        "Total Time": total_time,
        "Waiting Time": wait_time,
        "WIP": wip,
        "PCE (%)": pce
    })

summary = pd.DataFrame(results)

print(summary.round(2).to_string(index=False))

summary.to_csv("process_summary.csv", index=False)
