# The marks obtained by a student in 3 different subjects are input by the user. Your
#     function should calculate the average of subjects and display the grade. The student
#     gets a grade as per the following rules:
#     Average Grade
#     90-100 A
#     80-89 B
#     70-79 C
#     60-69 D
#      0-59 F

m1= int(input("Enter the marks"))
m2= int(input("Enter the marks"))
m3= int(input("Enter the marks"))

avg = (m1+m2+m3)/3

if(90 <= avg <= 100):
    print("A")
elif(80 <= avg  <=89):
    print("B")
elif(70 <= avg <= 79):
    print("C")
elif(60 <= avg <= 69):
    print("D")
elif(0 <= avg <= 59):
    print("F")

