#   Write a function that prompts the user to input a year and determine whether the year is a leap  year or not. Leap Years are any year that can be    evenly divided by 4.
#    A year that is evenly divisible by 100 is a leap year only if it is also evenly divisible by    400.
#    Example :
#    1992 Leap Year
#    2000 Leap Year
#    1900 NOT a Leap Year
#    1995 NOT a Leap Year

inp = 0
def inputData():
    global inp
    inp = int(input("enter the year"))

inputData()
print(inp)

if(inp % 4 == 0 and inp % 100 != 0):
    print("it is a leap year")
elif(inp % 400==0):
      print("it is a leap year")
elif(inp % 100 == 0 and inp % 400 == 0 ):    
         print("year is leap year")   
else:
     print("it is not a leap year")     
 

 
