class moistMath:
    def __init__(self, length, width, hight, occoupants, occ_output, airExchangerate, startingHumid):
        self.length = length
        self.width = width
        self.hight = hight
        self.occupants = occoupants
        self.occ_output = occ_output
        self.airExchangerate = airExchangerate
        self.startingHumid = startingHumid
 
    def calc_humid(self):
        volume = self.length*self.width*self.hight
        moisture1hr = self.startingHumid + (self.occupants * self.occ_output / volume) * (1 - self.airExchangerate)
        print(moisture1hr)
 
newclass = moistMath(length=5,width=4,hight=2.5,occoupants=3,occ_output=40,airExchangerate=0.25,startingHumid=10)
 
newclass.calc_humid()