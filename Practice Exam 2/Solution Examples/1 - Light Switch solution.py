"""Example solution for the Lighting Controller task."""

from LightController import LightSwitch

light = LightSwitch("Lamp", "Living Room")

light.SwitchLight("ON")
light.SwitchLight("ON")
light.SwitchLight("OFF")
light.SwitchLight("OFF")
light.SwitchLight("Toggle")
light.SwitchLight("Toggle")

previous_status = light.status
light.SwitchLight("invalid")
print("State unchanged:", light.status == previous_status)
