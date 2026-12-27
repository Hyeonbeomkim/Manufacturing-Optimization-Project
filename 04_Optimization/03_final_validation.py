
import pandas as pd
import numpy as np
from scipy import stats

def load_results(file):

    counter = pd.read_excel(
        file, sheet_name="CounterStatsByRep"
    )

    data = counter.pivot(
        index="Replication",
        columns="Name",
        values="RecordedValue"
    )

    discrete = pd.read_excel(
        file, sheet_name="DiscreteTimeStatsByRep"
    )

    waiting = discrete[
        (discrete["Name"] == "Raw Material") &
        (discrete["Type"] == "Wait Time")
    ].set_index("Replication")["Average"]

    data["Total Output"] = (
        data["Good_Count"] + data["Defect_Count"]
    )

    data["Waiting Time"] = waiting

    return data.sort_index()


original = load_results("Scenario_02_v2_rpt.xlsm")
final = load_results("Final_Optimized_Model_rpt.xlsm")

# Check whether the first 30 replications repeat
repeated = (
    len(original) == 30
    and len(final) == 100
    and np.allclose(original, final.iloc[:30])
)

print("First 30 replications repeated:", repeated)

if repeated:
    validation = final.iloc[30:]
else:
    validation = final

print("Validation replications:", len(validation))

# Calculate confidence intervals
for metric in ["Good_Count", "Total Output", "Waiting Time"]:

    values = validation[metric]

    n = len(values)
    mean = values.mean()
    hw = stats.t.ppf(0.975, n - 1) * values.std() / np.sqrt(n)

    print("\n", metric)
    print("Average:", round(mean, 4))
    print("95% CI:", round(mean - hw, 4), "~", round(mean + hw, 4))

validation.to_csv("final_validation_results.csv")

print("\nOutput target met:", validation["Total Output"].mean() >= 90)
print("Waiting target met:", validation["Waiting Time"].mean() <= 15)
