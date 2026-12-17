class MoistMath:

    def __init__(self, length, width, hight, occupants, airExhange, humidity, vapourAdd):
        self.length = length
        self.width = width
        self.hight = hight
        self.occupants = occupants
        self.airExhange = airExhange
        self.humidity = humidity
        self.vapourAdd = vapourAdd
        self.volume = None


    def roomCalc(self):
            roomVolume = self.length * self.width * self.hight
            self.volume = roomVolume
            return roomVolume

    def moistCalc(self):
        if self.volume == None:
             return "Room Volume not calculated, use the roomCalc function"
        else:
            moisture = self.humidity + (self.occupants * self.vapourAdd / self.volume) * (1 - self.airExhange)
            return moisture

MMath = MoistMath(10, 10, 20, 20, .5, 10, 40)
room = MMath.roomCalc()
moist = MMath.moistCalc()

print(f"The room volume is {room} m³\nHumidity in the room after one hour is {moist:.2f}")
