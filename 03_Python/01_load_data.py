import pandas as pd

file = "Baseline_Model_v2_rpt.xlsm"

df = pd.read_excel(
    file,
    sheet_name="CounterStatsByRep"
)

df = df[["Replication", "Name", "RecordedValue"]]

result = df.pivot(
    index="Replication",
    columns="Name",
    values="RecordedValue"
)

print(result)
print("\nAverage:")
print(result.mean())