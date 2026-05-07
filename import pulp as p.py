import pulp as p
from scipy.optimize import linprog

Lp_prob = p.LpProblem('Problem1', p.LpMaximize)

x1 = p.LpVariable("x1", lowBound=0)
x2 = p.LpVariable("x2", lowBound=0)
x3 = p.LpVariable("x3", lowBound=0)

Lp_prob += 1600*x1 + 1300*x2 + 600*x3

Lp_prob += 2*x1 + 1.5*x2 + x3 <= 24

print(Lp_prob)

status = Lp_prob.solve()
print(p.LpStatus[status])

print("x1 =", p.value(x1))
print("x2 =", p.value(x2))
print("x3 =", p.value(x3))
print("Objective =", p.value(Lp_prob.objective))