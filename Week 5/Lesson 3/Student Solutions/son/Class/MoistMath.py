class MoistMath:
    def __init__(self, length: float, width: float, height: float, persons: int, air_rate: float, start_humidity: float, occupancy_additional_humidity: float):
        self.length = length
        self.width = width
        self.height = height
        self.persons = persons
        self.air_rate = air_rate
        self.start_humidity = start_humidity

        self.occupancy_additional_humidity = occupancy_additional_humidity

    def humidity_after_one_hour(self):
        volume = self.length * self.width * self.height
        return self.start_humidity + (self.persons * self.occupancy_additional_humidity / volume) * (1 - self.air_rate)
