####################################
#__________section 1________________
####################################
device_name ="ESP32"
samples = "10"
voltage= "3.3"
readings = [12, 15, 9, 20]
print(device_name)
print(samples)
print(voltage)
for values in readings:
    print(values)


################################### 
#__________section 2__________
###################################

#___________________________________
#____________part1__________________
def battery_status(percent):
    if percent<0 or percent>100:
        print("Invalid percentage")
    elif (percent < 20):
        print("LOW BATTERY")
    elif (percent > 80):
        print("FULL")
    else:
        print("OK")

battery_status(10)
battery_status(50)
battery_status(90)
battery_status(120)
#_________________________________________
#__________________part2__________________

temps = [36.5, 37.2, 38.1, 35.8, 39.0]
def flag_temps(temps):
    for temp in temps:
        if temp > 37.5:
            print(f"{temp} -> HIGH")
        else:
            print(f"{temp} -> OK")
flag_temps(temps)
#_________________________________________
#__________________part3__________________

readings = [2.9, 3.1, 3.0, 2.8,]
def print_max(readings):
     max_value = readings[0]
     for value in readings:
         if value > max_value:
                max_value = value
                print (f"Max reading =  {max_value}")               

print_max(readings)

#_________________________________________
#__________________part4__________________


readings = [12, 15, 9, 20, 14]
def print_average(readings):
     for numero in readings:
            total = sum (readings)      
     average = total / len(readings)
     print (f"Average =  {average}") 
print_average(readings)
