"""
LIGHTING CONTROLLER

Create a class called LightSwitch in the LightController file. Its constructor should take a
light name and room name. (ex: "Lamp", "Living Room"). The class should store the light name, room name, and status (if its off or on)
Each light should start in the OFF state.

Add a method called SwitchLight(command) with the following behaviour:
- "Toggle": switch the light to the opposite state.
- "ON": switch the light on. If it is already on, print an error message.
- "OFF": switch the light off. If it is already off, print an error message.
- Any other command: print an error message and leave the state unchanged.

Print the light's current state after each valid command.

Create a light, and run the code below.

This is the Expected Output:

Lamp in Living Room is ON.
Error: the light is already ON.
Lamp in Living Room is ON.
Lamp in Living Room is OFF.
Error: the light is already OFF.
Lamp in Living Room is OFF.
Lamp in Living Room is ON.
Lamp in Living Room is OFF.
Error: invalid command.
State unchanged: True

"""
#Add necessary code here, if you want to
from LightController import LightSwitch

light = LightSwitch("Lamp", "Living Room", "OFF")

#Dont change the following code: 
light.SwitchLight("ON")
light.SwitchLight("ON")
light.SwitchLight("OFF")
light.SwitchLight("OFF")
light.SwitchLight("Toggle")
light.SwitchLight("Toggle")

previous_status = light.status
light.SwitchLight("invalid")
print("State unchanged:", light.status == previous_status)
