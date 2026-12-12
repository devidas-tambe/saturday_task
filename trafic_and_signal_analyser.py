
#smart traffic signal Analyser

bike=100
car=120
bus=50
truck=95

total_vehicles=bike+car+bus+truck

print(f"Total number of vehicles: {total_vehicles}")

bike_per=(bike/total_vehicles)*100
car_per=(car/total_vehicles)*100
bus_per=(bus/total_vehicles)*100
truck_per=(truck/total_vehicles)*100 

print(f"""
Bike: {bike_per:.2f}%
Car: {car_per:.2f}%
Bus: {bus_per:.2f}%
Truck: {truck_per:.2f}%
""")

heavy_vehicles=bus+truck
print(f"Total number of heavy vehicles (Bus + Truck): {heavy_vehicles}")

heavy_vehicles_per=(heavy_vehicles/total_vehicles)*100
print(f"Percentage of heavy vehicles: {heavy_vehicles_per:.2f}%")

if heavy_vehicles_per>40:
    print("heavy traffic")
else:
    print("low traffic")

if bike > car and bike > bus and bike > truck:
    print(f"Bike has the highest count: {bike}")

elif car > bus and car > truck and car > bike:
    print(f"Car has the highest count: {car}")

elif bus > truck and bus > bike and bus > car:
    print(f"Bus has the highest count: {bus}")

else:
    print(f"Truck has the highest count: {truck}")