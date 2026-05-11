from pulp import *

# Create optimization problem
problem = LpProblem("Business_Optimization", LpMaximize)

# Decision variables
product_A = LpVariable("Product_A", lowBound=0, cat='Continuous')
product_B = LpVariable("Product_B", lowBound=0, cat='Continuous')

# Objective function (Profit)
problem += 50 * product_A + 40 * product_B, "Total Profit"

# Constraints
problem += 2 * product_A + product_B <= 100
problem += product_A + 2 * product_B <= 80

# Solve problem
problem.solve()

# Print results
print("Optimization Status:", LpStatus[problem.status])

print("Optimal Production:")

print("Product A =", product_A.varValue)

print("Product B =", product_B.varValue)

print("Maximum Profit =", value(problem.objective))