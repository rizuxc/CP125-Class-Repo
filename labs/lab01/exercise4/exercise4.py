# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type, hour):
    if vehicle_type == "Electric":
        hourly = 2
    elif vehicle_type == "Hybrid":
        if hour <= 6 or hour >= 22:
            hourly = 2.0
        else:
            hourly = 5.0
    else:
        hourly = 5.0
    return hourly

print(get_hourly_rate("Hybrid", 23))
print(get_hourly_rate("Hybrid", 13))
print(get_hourly_rate("Sedan", 2))    