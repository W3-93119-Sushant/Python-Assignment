# Input a string from user and display unique characters in it. Hint: list(str) convert string to list of chars.
s = input("Enter the string")
list01 = list(s)
print(list01)
s1 = set(list01)
l = list(s1)
print(l)
