"""
MoistMath

Create a class named MoistMath. 
  Its constructor should take: 
    the room's length, 
    width in metres 
    height in metres, 
    the number of occupants,
    the air exchange rate

Add a method that calculates the room's absolute humidity after one hour, in g/m³.


Use this simplified model:
- The starting and incoming air humidity is 10 g/m³.
- Each occupant adds 40 g of water vapour during the hour.
- The air exchange rate is the fraction of the added moisture removed during
  the hour, from 0 to 1 (for example, 0.25 means 25%).

Humidity after one hour:
starting humidity + (occupants * an occupants output / room volume) * (1 - air_exchange_rate)

YOUR CODE
"""


