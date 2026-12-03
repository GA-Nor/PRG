from LightController import LightSwitch

light = LightSwitch("Kjokken Bord", ["Kjokken", "Stue"], "OFF")

light.SwitchLight("ON")
light.SwitchLight("ON")
light.SwitchLight("OFF")
light.SwitchLight("OFF")
light.SwitchLight("Toggle")
light.SwitchLight("Toggle")

previous_status = light.status
light.SwitchLight("invalid")
print("State unchanged:", light.status == previous_status)
