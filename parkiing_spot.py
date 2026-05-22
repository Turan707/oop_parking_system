from datetime import datetime

class ParkingSpot:
    def __init__(
        self,
        number_of_spot
    ):
        self.is_occupied = False
        self.car = None
        self.entry_time = None
        self.number_of_spot = number_of_spot
        
    def park_car(self, car):
        self.car = car
        self.is_occupied = True
        self.entry_time = datetime.now()
        print(f'Car parked in spot {self.number_of_spot}')
        
    def remove_car(self):
        self.car = None
        self.is_occupied = False
        self.entry_time = None
        print('The car drove away')
        
    def calculate_price(self, hour_price):
        if not self.entry_time:
            return 0
        
        time_spent = datetime.now() - self.entry_time
        hours = time_spent.total_seconds() / 3600
        
        return hours * hour_price
        
    def check_is_free(self):
        return not self.is_occupied
    