# Lab 03 Exercise 3: Cinema Seat Finder

def has_adjacent_seats(row):
    for i in range(len(row) - 1):
        if row[i] == 0 and row[i + 1] == 0:
            return True
    return False