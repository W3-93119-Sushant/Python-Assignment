# 2. A function that call itself is called as recursive function. Write a recursive function to calculate power.

num1 = int(input("enter the number"))
num2 = int(input("enter the power"))
num = 1
def calRecur():
    global num
    num = num1*num
    global num2
    num2 = num2-1
    if(num2 != 0):
         calRecur()
    

calRecur()

print("final value is : ", num)