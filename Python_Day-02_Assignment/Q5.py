# Write a function that prompts the user to input number of calls and calculate the monthly   telephone bills as per the following rule:
#    Minimum Rs. 200 for up to 100 calls.
#    Plus Rs. 0.60 per call for next 50 calls.
#    Plus Rs. 0.50 per call for next 50 calls.
#    Plus Rs. 0.40 per call for any call beyond 200 calls.

calls = 0
bill = 200
tot = 0
def input2():
    global calls
    calls = int(input("Enter no. of calls : "))
input2()

if(calls <= 100):
    print("Your bill is : ", bill)
     
tot = bill


# print(tot)


if(calls <= 150 and calls >100):
    tot = tot+ ((calls-100)*0.60)
    print(tot)

if(calls <=200  and calls >=150):
    tot = ((calls-100)*0.60) + (calls-150)*0.50 +tot
    print(tot)



if( calls > 200):
    tot = tot +((calls-150)*0.50) + ((calls-100)*0.60) +((calls -200)*0.40)

    print(tot)





































# elif(calls <=150):
#     print("tot : " , tot)
#     bill = bill + (calls-100)*0.60
#     print("Your bill is : " ,bill)
# elif(calls <= 200):
    
#     bill = bill + (calls-150)*0.50
#     print("Your bill is : " ,bill)
# elif(calls > 200):
#     bill = bill + ((calls-200)*0.40)
#     print("Your bill is : " ,bill)

# if(calls <=150):







