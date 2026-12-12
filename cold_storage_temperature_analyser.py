

whether_temp=25
humidity = 50

if whether_temp > -2 and whether_temp < 12 :
    print("Temperature accept")
else:
    print("temperature not accept")

if humidity > 30 and humidity < 60:
    print("accept humidity")

else:
    print("humidity not accept")

if whether_temp > -2 and whether_temp < 12 and humidity > 30 and humidity < 60:
    print("storage is safe for storage")