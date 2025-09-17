# 1. Write two functions to calculate an area of a rectangle and perimeter of the rectangle.

len = int(input("enter length"))
bre = int(input("enter breadth"))

def fun(len,bre):
    print("area is : ", len*bre)
    print("perimeter is : ", 2*(len+bre))

fun(len,bre)


