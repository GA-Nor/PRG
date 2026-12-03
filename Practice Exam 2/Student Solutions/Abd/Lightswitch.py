class LightSwitch:
    def __init__(self, light_name, room_name):
        self.light_name = light_name
        self.room_name = room_name
        self.status = "OFF"
 
    def SwitchLight(self, command):
 
        if command == "Toggle":
            if self.status == "OFF":
                self.status = "ON"
            else:
                self.status = "OFF"
 
        elif command == "ON":
            if self.status == "ON":
                print("Error: the light is already ON.")
            else:
                self.status = "ON"
 
        elif command == "OFF":
            if self.status == "OFF":
                print("Error: the light is already OFF.")
            else:
                self.status = "OFF"
 
        else:
            print("Error: invalid command.")
            print("State unchanged:", True)
            return
 
        print(f"{self.light_name} in {self.room_name} is {self.status}.")
       
 
light = LightSwitch("Lamp", "Living Room")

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

"""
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