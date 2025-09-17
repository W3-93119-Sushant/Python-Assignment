Input = ((10, 10, 10, 12), (30, 45, 56, 45), (81, 80, 39, 32), (1, 2, 3, 4))
num = 0
for i1 in range(len(Input[num])):
    num1,num2,num3,num4 = Input[i1]
    tot = (num1+num2+num3+num4)/4
    print(tot)