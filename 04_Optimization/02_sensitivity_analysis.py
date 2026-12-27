
import pandas as pd
import gurobipy as gp
from gurobipy import GRB

df = pd.read_csv("cost_optimization_results.csv")
df = df.set_index("Scenario")

scenarios = df.index.tolist()

results = []

def solve_scenario(cost, wait_limit):

    profit = df["Net Contribution"].copy()

    profit["Scenario 2"] += 80000 - cost

    model = gp.Model("Sensitivity")
    model.Params.OutputFlag = 0

    x = model.addVars(scenarios, vtype=GRB.BINARY)

    model.setObjective(
        gp.quicksum(profit[s] * x[s] for s in scenarios),
        GRB.MAXIMIZE
    )

    model.addConstr(
        gp.quicksum(x[s] for s in scenarios) == 1
    )

    model.addConstr(
        gp.quicksum(
            df.loc[s, "Total Output"] * x[s]
            for s in scenarios
        ) >= 90
    )

    model.addConstr(
        gp.quicksum(
            df.loc[s, "Waiting Time"] * x[s]
            for s in scenarios
        ) <= wait_limit
    )

    model.optimize()

    if model.Status == GRB.OPTIMAL:

        selected = next(s for s in scenarios if x[s].X > 0.5)

        results.append({
            "S2 Cost": cost,
            "Waiting Limit": wait_limit,
            "Optimal Scenario": selected,
            "Daily Contribution": model.ObjVal
        })

    else:

        results.append({
            "S2 Cost": cost,
            "Waiting Limit": wait_limit,
            "Optimal Scenario": "Infeasible",
            "Daily Contribution": None
        })

    model.dispose()


# Experiment 1: Increase Scenario 2 cost
for cost in [80000, 120000, 150000, 160000, 200000]:
    solve_scenario(cost, 15)

# Experiment 2: Tighten waiting time limit
for limit in [15, 10, 8, 6]:
    solve_scenario(80000, limit)

summary = pd.DataFrame(results)

print(summary.round(2).to_string(index=False))

summary.to_csv("sensitivity_results.csv", index=False)

