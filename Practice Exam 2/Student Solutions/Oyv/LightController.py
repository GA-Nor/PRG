#Use this to create the class

class LightSwitch:
    def __init__(self, light = "", roomName = "", status = ""):
        self.lightName = light
        self.roomName = roomName
        self.status = status

    def SwitchLight(self, command):
        if command == "Toggle":
            self.status = "ON" if self.status == "OFF" else "OFF"
            print(f"Lamp in {self.roomName} is {self.status}")
        elif command == "ON":
            if self.status == "ON":
                print(f"Error: the light is already {self.status}")
            else:
                self.status = "ON"
                print(f"Lamp in {self.roomName} is {self.status}")
        elif command == "OFF":
            if self.status == "OFF":
                print(f"Error: the light is already {self.status}")
            else:
                self.status == "OFF"
                print(f"Lamp in {self.roomName} is {self.status}")
        else: 
                print("Error: invalid command.")
        return

