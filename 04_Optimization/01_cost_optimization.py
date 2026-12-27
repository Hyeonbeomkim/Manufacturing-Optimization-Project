
import pandas as pd
import gurobipy as gp
from gurobipy import GRB

# Load Arena results
production = pd.read_csv("scenario_summary.csv")
process = pd.read_csv("process_summary.csv")

df = production.merge(process, on="Scenario")
df = df.set_index("Scenario")

# Cost assumptions (KRW)
unit_margin = 20000
defect_cost = 5000
wip_cost = 1000

improvement_cost = {
    "Baseline": 0,
    "Scenario 1": 150000,
    "Scenario 2": 80000,
    "Scenario 3": 130000
}

df["Improvement Cost"] = df.index.map(improvement_cost)

# Calculate daily net contribution
df["Net Contribution"] = (
    df["Good Products"] * unit_margin
    - df["Defective Products"] * defect_cost
    - df["WIP"] * wip_cost
    - df["Improvement Cost"]
)

# Create optimization model
model = gp.Model("Manufacturing_Optimization")

scenarios = df.index.tolist()

# Decision variables
x = model.addVars(scenarios, vtype=GRB.BINARY)

# Objective function
model.setObjective(
    gp.quicksum(
        df.loc[s, "Net Contribution"] * x[s]
        for s in scenarios
    ),
    GRB.MAXIMIZE
)

# Select exactly one scenario
model.addConstr(gp.quicksum(x[s] for s in scenarios) == 1)

# Production target
model.addConstr(
    gp.quicksum(
        df.loc[s, "Total Output"] * x[s]
        for s in scenarios
    ) >= 90
)

# Waiting time target
model.addConstr(
    gp.quicksum(
        df.loc[s, "Waiting Time"] * x[s]
        for s in scenarios
    ) <= 15
)

model.optimize()

print("\nScenario Economics")
print(df[["Net Contribution", "Improvement Cost"]].round(2))

if model.Status == GRB.OPTIMAL:

    for s in scenarios:
        if x[s].X > 0.5:
            print("\nOptimal Scenario:", s)
            print("Daily Net Contribution:", round(model.ObjVal), "KRW")

else:
    print("No optimal solution found.")

df.to_csv("cost_optimization_results.csv")
