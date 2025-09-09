# 7. Write a Python program to convert kilometers to metre.

def km_to_meters(km):

    #1km = 1000 meter
    meter = km * 1000
    return meter

def meter_to_cms(meter):
   
   cm = meter * 100
   return cm

km = int(input("enter kelometer: "))
meter = km_to_meters(km)

print(f"{km} kelometer are {meter} meters and {meter} are {meter_to_cms(meter)} centimeter")

