from Class.MoistMath import MoistMath

print(f"Humidity after one hour: {MoistMath(length=5, width=4, height=2.5, persons=3, air_rate=0.25, start_humidity=10, occupancy_additional_humidity=40).humidity_after_one_hour():.2f} g/m³")

