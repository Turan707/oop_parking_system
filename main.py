import time
from cars import Car
from parking import Parking

car_1 = Car('11-AA-111', 'Mercedes')
car_2 = Car('66-GG-666', 'Audi')

parking = Parking('Gay Parking')

parking.add_parking_spots()

parking.park_car(car_1)
parking.park_car(car_2)

parking.show_free_spots()

parking.remove_car('11-AA-111')
time.sleep(2)

parking.show_free_spots()

parking.show_income()

