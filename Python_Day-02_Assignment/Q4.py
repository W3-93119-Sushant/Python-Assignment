#Write a Python function to Convert Celsius To Fahrenheit vice versa.
#fahrenheit = (celsius * 1.8) + 32
# (°C × 9/5) + 32
# 5/9 x (F - 32)
celsius = int(input("enter the degree"))
fahrenheit = int(input("enter the fahrenheit"))
def fahreToCel():
    print("Fahrenheit to Celsius",((5/9)*(fahrenheit-32)))
def CelToFeri():
    print("Celsius To Fahrenheit",((celsius*1.8)+32))

fahreToCel()
CelToFeri()

