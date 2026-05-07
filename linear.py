from gekko import GEKKO

m = GEKKO()



x, y, z = m.Array(m.Var, 3, lb=0)

m.Equations([
    2*x + y + 3*z <= 120,
    x + 3*y + 3*z <= 150,
    2*x + 2*y + z <= 100
])

m.Maximize(30*x + 50*y + 40*z)

m.solve(disp=False)

print(x.value[0], y.value[0], z.value[0])
print(m.options.objfcnval)