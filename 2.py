class vehicle:
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage
modelX = vehicle(345,20)
print(f"Model max speed : - {modelX.max_speed}\nModel mileage : - {modelX.mileage}")