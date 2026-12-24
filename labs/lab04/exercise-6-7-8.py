#Student Name: Ahmad Rizky bin Sohipin
#Class : C01

#Exercise 6

def find_overdraft_days(start, transactions):
    balance = start
    overdraft_days = []

    for day in range(len(transactions)):
        balance += transactions[day]
        if balance < 0:
            overdraft_days.append(day)

    return overdraft_days

print(find_overdraft_days(100, [-50, -80, -10, 200, -300]))

#Exercise 7

def get_dry_spells(rainfall):
    spells = []
    n = len(rainfall)
    i = 0

    while i < n:
        if rainfall[i] != 0:
            i += 1
            continue

        start = i
        while i < n and rainfall[i] == 0:
            i += 1
        spells.append(i - start)

    return spells


def find_longest_spell(rainfall):
    spells = get_dry_spells(rainfall)
    longest = 0
    for length in spells:
        if length > longest:
            longest = length
    return longest

#Exercise 8

def find_personal_bests(times):
    if not times:
        return []

    best_time = times[0]
    personal_bests = [0]

    for i in range(1, len(times)):
        if times[i] < best_time:
            best_time = times[i]
            personal_bests.append(i)

    return personal_bests

