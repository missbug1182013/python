class vehicle():
    def __init__(self, brand, max_speed):
        self.brand = brand
        self.max_speed = max_speed
class car(vehicle):
    def __init__(self, model, car_seats, brand, max_speed):
        self.model = model
        self.car_seats = car_seats
        super().__init__(brand, max_speed)