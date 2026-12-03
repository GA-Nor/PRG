class LightSwitch:
    def __init__(self, light_name, room_name):
        self.light_name = light_name
        self.room_name = room_name
        self.status = "OFF"

    def SwitchLight(self, command):
        if command == "Toggle":
            if self.status == "ON":
                self.status = "OFF"
            else:
                self.status = "ON"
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
            return

        print(f"{self.light_name} in {self.room_name} is {self.status}.")
