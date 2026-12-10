# Lab 03 Exercise 2: Subway Station Hop Counter

def find_station(stations, station_name):
    for i in range(len(stations)):
        if stations[i] == station_name:
            return i
    return -1

def count_stops(stations, end, start):
    starting = find_station(stations, start)
    ending = find_station(stations, end)

    if starting == -1 or ending == -1:
        return -1

    stops = abs(ending - starting)
    return stops