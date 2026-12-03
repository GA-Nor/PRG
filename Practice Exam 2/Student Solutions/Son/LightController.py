class LightSwitch:
    def __init__(self, light_name, rooms, status):
        self.light_name = light_name
        self.rooms = rooms
        self.status = status

    def SwitchLight(self, command):
        if command == "ON":
            if self.status == "ON":
                print("Light is already ON in the following rooms: " + ", ".join(self.rooms))
            else:
                print("Light is now ON in the following rooms: " + ", ".join(self.rooms))
            self.status = command
        elif command == "OFF":
            if self.status == "OFF":
                print("Light is already OFF in the following rooms: " + ", ".join(self.rooms))
            else:
                print("Light is now OFF in the following rooms: " + ", ".join(self.rooms))
            self.status = command
        elif command == "Toggle":
            self.status = "OFF" if self.status == "ON" else "ON"
            print("Light is now " + self.status + " in the following rooms: " + ", ".join(self.rooms))
        else:
            print("Error: Invalid command. Please use 'ON' or 'OFF'.")