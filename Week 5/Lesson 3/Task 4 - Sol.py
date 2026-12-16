"""
This needs to be in a class.    

constructor:
def __init__(self, length, width, height, occupants, occ_output airExchangeRate, startingHumid)
    self.length = length
    etc...

def calc_humid(self)
    use self. variables
    l = self.length
    w = self.width
    h = self.height
    
    ro0m_volume = l*h*w

    Humidity after one hour:
    starting humidity + (occupants * an occupants output / room volume) * (1 - air_exchange_rate)
        

we return moisture_after_1hr in g/m3, this is likely a float.



------------------------------
Alternative: just use a function, skip the class

calc_humid(length, width, height, occupants, occ_output,airExchangeRate, startingHumid)




we return moisture_after_1hr in g/m3, this is likely a float.

----If using Class-----
newMoist = MoistMath(params)
humidity = newMoist.calc_humid()
print(f"The current abs. humidity is: {humidity}")

-----No class ------
h = calc_humid(params)
print(f"The current abs. humidity is: {h}")
"""