# Lab 03 Exercise 5: Race Overtake Detector

def find_position(checkpoint, car_number):
    for i in range(len(checkpoint)):
        if checkpoint[i] == car_number:
            return i

def did_overtake(checkpoint1, checkpoint2, car_number1, car_number2):
    start_car1 = find_position(checkpoint1, car_number1)
    start_car2 = find_position(checkpoint1, car_number2)

    end_car1 = find_position(checkpoint2, car_number1)
    end_car2 = find_position(checkpoint2, car_number2)

    if start_car1 > start_car2 and end_car1 < end_car2:
        return True

    return False