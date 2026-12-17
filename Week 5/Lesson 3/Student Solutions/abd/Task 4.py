class moistmath:    
 
    def __init__(self, length, width, height, occupants, occ_output airExchangeRate, startingHumid)
    self.length = length
    self.width = width
    self.height = height
    self.occupants = occupants
    self.occ_output = occ_output
    self.airExchangeRate =airExchangeRate
    self.startingHumid = startingHumid
 
def calc_humid(self)
    l = self.length
    w = self.width
    h = self.height
   
    ro0m_volume = l*h*w
 
    #Humidity after one hour:
    #10 g/m³ + (occupants * an occupants output / room volume) * (1 - air_exchange_rate)
       
 
#we return moisture_after_1hr in g/m3, this is likely a float.
 
 
"""
------------------------------
Alternative: just use a function, skip the class
 
calc_humid(length, width, height, occupants, occ_output,airExchangeRate, startingHumid)
 
"""