from parkiing_spot import ParkingSpot

class Parking:
    
    MAX_SPOTS = 5
    
    def __init__(
        self, 
        name_of_parking,
        
    ):
        self.spots_list = []
        self.hour_price = 100
        self.name_of_parking = name_of_parking
        self.is_free_spot = False
        self.total_income = 0
        
    def add_parking_spots(self):
        for spt in range(1, self.MAX_SPOTS+1):
            spot = ParkingSpot(spt)
            self.spots_list.append(spot)
            
    def park_car(self, car):
        
        for spot_ in self.spots_list:
            if spot_.check_is_free():
                spot_.park_car(car)
                print(f'Car "{car.license_plate}" parked in {spot_.number_of_spot}')
                
                return
            
    def remove_car(self, license_plate):
                
        for spot_ in self.spots_list:
            
            if spot_.car and spot_.car.license_plate == license_plate:
                cost = spot_.calculate_price(self.hour_price)
                self.total_income += cost
                
                print(f'Price$ - {cost}')
                
                spot_.remove_car()
                return
            
    def show_free_spots(self):
        
        for spot in self.spots_list:
            if spot.check_is_free():
                print(f'Spot {spot.number_of_spot} is free!')
                
    def is_full(self):
        
        for spot in self.spots_list:
            if spot.check_is_free():
                return False
        return True
                
    def show_income(self):
        print(f'Total income: {self.total_income}$')
        
            
    
                
                
        


        
    
        
        