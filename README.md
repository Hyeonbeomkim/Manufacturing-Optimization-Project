# Manufacturing Process Optimization

**Author:** Hyeonbeom Kim
**University:** University at Buffalo
**Major:** Industrial Engineering

## Live Dashboard

[Launch Interactive Dashboard](https://hyeonbeomkim-projects.streamlit.app)

## Project Overview

This independent project investigates manufacturing
bottlenecks and identifies cost-effective process
improvement strategies using discrete-event simulation,
statistical analysis, and mathematical optimization.

## Tools and Technologies

- Arena Simulation
- Python (Pandas, Matplotlib)
- Gurobi Optimizer
- Streamlit
- Git and GitHub

## Methodology

1. Develop a baseline manufacturing simulation.
2. Identify bottlenecks using waiting time and utilization.
3. Design and simulate three improvement scenarios.
4. Compare production and process performance.
5. Evaluate statistical significance using confidence intervals.
6. Select the optimal scenario using binary optimization.
7. Conduct sensitivity analysis and additional simulation tests.
8. Develop an interactive decision-support dashboard.

## Improvement Scenarios

| Scenario | Improvement Strategy |
|---|---|
| Baseline | Original manufacturing system |
| Scenario 1 | Increase assembly capacity |
| Scenario 2 | Reduce assembly processing time |
| Scenario 3 | Reduce assembly and machining processing times |

## Key Results

Scenario 2 was selected under the baseline cost
assumptions and operational constraints.

| Performance Metric | Baseline | Scenario 2 | Improvement |
|---|---:|---:|---:|
| Good Products per Day | 72.20 | 89.63 | +24.15% |
| Waiting Time (min) | 41.47 | 9.64 | -76.75% |
| Average WIP | 11.55 | 4.71 | -59.27% |
| Daily Net Contribution (KRW) | 1,411,947 | 1,682,128 | +19.14% |

## Statistical Analysis

Each initial scenario was evaluated using 30 replications.
All three improvement scenarios showed statistically
significant improvements in good product output compared
with the baseline.

Differences between the three improvement scenarios
were not statistically significant.

## Optimization and Sensitivity Analysis

A binary optimization model was developed using Gurobi
to maximize daily net contribution under production
and waiting time constraints.

Sensitivity analysis examined how improvement costs
and waiting time limits affect the optimal decision.

## Additional Simulation Assessment

An additional 70 replications of the selected scenario
were evaluated.

- Average good products: 86.99 per day
- Average total output: 91.51 per day
- Average waiting time: 7.22 minutes

Both targets were satisfied based on sample means.
However, the 95% confidence interval for total output
did not establish that the true mean exceeds 90 units.

## Interactive Dashboard

The Streamlit dashboard allows users to modify cost
assumptions and operational constraints to compare
feasible scenarios and identify the best alternative.

The dashboard uses direct comparison of candidate
scenarios rather than running Gurobi on the cloud.

## Limitations

This project uses simulated manufacturing data and
hypothetical cost assumptions. The results have not
been validated against a real manufacturing facility.

The optimization is limited to the four modeled scenarios.

## Korean Summary

Arena 시뮬레이션, Python 데이터 분석 및 Gurobi
최적화를 활용한 제조공정 개선 개인 프로젝트입니다.

공정별 병목현상을 분석하고 개선 시나리오를 비교하여
양품 생산량 24.15% 증가 및 평균 대기시간 76.75%
감소의 시뮬레이션 결과를 도출했습니다.
