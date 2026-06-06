class vehicle: 
    def __init__(self, max, mileage):
        self.max= max
        self.mileage = mileage

BMW_M5 = vehicle(350, 10)
print("The maximum speed of the BMW M5 is: ", BMW_M5.max)
print("The mileage of the BMW M5 is: ", BMW_M5.mileage)