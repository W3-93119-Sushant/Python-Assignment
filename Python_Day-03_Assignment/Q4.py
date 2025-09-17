#  Given stock prices over 7 days:
#    prices = [105, 110, 108, 112, 115, 116, 114].

#    - Compute the 3-day rolling average using slicing.
#    - Explanation:
#      - (105+110+108)/3 ≈ 107.67
#      - (110+108+112)/3 = 110.0
#      - ... and so on

prices = [105, 110, 108, 112, 115, 116, 114]

l1 = prices[0:3]
l2 = prices[1:4]
l3 = prices[2:5]
l4 = prices[3:6]
l5 = prices[4:7]
tot = 0
num = 1 
def fun(list):
    for l in list:
        global tot
        tot = tot +l
        global num
         
        if(num == 3):
             
            y = tot/3
            print(y)
            num = 0
            tot = 0
             
        num = num +1

fun(l1)
fun(l2)
fun(l3)
fun(l4)
fun(l5)
 
        