# 3. Write functions to convert kilometers to meters, meters to centimeters, centimeters to millimeters, feets to inches, and inches to centimeter. Write a function distance_converter() that takes a distance, conversion type as a string (e.g. km to m, m to cm, etc.) and a conversion function as argument. This function does the conversion using given function and print the result. Input a distance from user and print all conversions.

distance = float(input("enter the distance"))
type01 = input("Enter the type of conversion : 1.kmToM 2.mToKm 3.mToCe 4.CeToMi 5.FeToIn 6.InToCe  ")
converted = 0
def kmToM(distance):
     return  distance *1000
     
def mToKm(distance):
    return distance//1000

def mToCe(distance):
    return distance *100
    
def CeToMi(distance):
    return distance *10
     
def FeToIn(distance):
    return distance *12
     
def InToCe(distance):
    return distance *2.54
     

def distance_converter(distance,type01,conFun):
    n = conFun(distance)
    print(n)

# distance_converter(distance,type01, conFun=)
    
match type01:
    case "kmToM":
        distance_converter(distance,type01,kmToM)
    case "mToKm":
        distance_converter(distance,type01,mToKm)
    case "mToCe":
        distance_converter(distance,type01,mToCe)
    case "CeToMi":
        distance_converter(distance,type01,CeToMi)
    case "FeToIn":
        distance_converter(distance,type01,FeToIn)
    case "InToCe":
        distance_converter(distance,type01,InToCe)






