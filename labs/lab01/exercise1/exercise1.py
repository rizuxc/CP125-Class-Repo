# Lab 01 Exercise 1: Road Trip Budgeter
def is_budget_sufficient(one_way_km, budget):
    trip = budget / 2 * 10
    whole_round_trip = one_way_km * 2

    if trip >= whole_round_trip:
        return True
    else:
        return False

test1 = is_budget_sufficient(100, 40)
test2 = is_budget_sufficient(100, 39)

print(test1)
print(test2)