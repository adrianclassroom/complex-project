from gekko import GEKKO

#PRE-REQUISITES:
# - Clean Data


# also create an ID for each thing

#1st Step AI analyzes the data from the database, either linked or provided.

    #After Getting the data it assigns a value to a list of all possible variables created.
    






#2nd Step , What do you actually want to do?(user writes the prompt AI assist him)


#CORE VARIBLE Lists

names = []              # entities (products, tasks, nodes, etc.)
products = []
facilities = []
customers = []
resources = []
time_periods = []
scenarios = []
routes = []

#Decision variables list

x = {}                  # general decision variable (production, flow, assignment)

production = {}         # amount produced
shipment = {}           # quantity shipped
inventory = {}          # stock levels
assignment = {}         # task/person/route assignment
selection = {}          # choose options (facility, project, etc.)
#Constraint Coefficient

#Objective Function - Costs
cost = {}
fixed_cost = {}
production_cost = {}
setup_cost = {}
transport_cost = {}
holding_cost = {}
penalty_cost = {}

#Integer Variables

workers = {}            # number of workers
machines = {}           # number of machines
vehicles = {}           # fleet size
batches = {}            # number of batches
orders = {}             # order counts

#Resource Limits / Capacities

labor = {}
machine_time = {}
material = {}
energy = {}
water = {}
space = {}

#Costs

cost = {}
fixed_cost = {}
production_cost = {}
setup_cost = {}
transport_cost = {}
holding_cost = {}
penalty_cost = {}

#Bounds on Variables

#Demand / Supply Variables

demand = {}
supply = {}
backlog = {}
unsatisfied_demand = {}
market_cap = {}
minimum_supply = {}

#Scheduling Variables
start_time = {}
end_time = {}
duration = {}
lateness = {}
tardiness = {}
completion_time = {}
shift = {}

#Transportation / Network Flow Variables  
flow = {}               # x[i,j] = flow from i to j
capacity = {}
arc_cost = {}
node_balance = {}
source = {}
sink = {}
distance = {}
shipping_cost = {}
fuel_cost = {}
capacity_usage = {}  

#Binary / Integer Programming Variables
cost = []
names = []
profits = []
time = []
materials = []
revenues = []

#Financial Variables
budget = {}
cash_flow = {}
profit_total = 0
revenue_total = 0
cost_total = 0







i = 1

while True:
    name = input(f"Name for variable {i} (Enter to stop): ")
    
    if name == "":
        break
    
    profit = float(input(f"Profit for {name}: "))
    t = float(input(f"Time (hours) for {name}: "))

    names.append(name)
    profits.append(profit)
    time.append(t)

    i += 1

print("\nVariables entered:")
for i in range(len(names)):
    print(f"x{i+1} ({names[i]}) | time: {time[i]} | profit: ${profits[i]}")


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