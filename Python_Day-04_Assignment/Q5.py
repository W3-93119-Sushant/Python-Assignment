# 7. Write a version of a palindrome recognizer that also accepts phrase palindromes such as "Go hanga salami I'm a lasagna hog.", "Was it a rat I saw?", "Step on no pets", "Sit on a potato pan, Otis", "Lisa Bonet ate no basil", "Satan, oscillate my metallic sonatas", "I roamed under it as a tired nude Maori","Rise to vote sir", or the exclamation "Dammit, I'm mad!". Note that punctuation, capitalization, and spacing are usually ignored.

text = input("enter the string")
mod = text.lower()

table = str.maketrans({
    "," : "",
    "!" : "",
    "'" : "",
    "?" : ""
})

s1 = mod.translate(table)
 


mod01 = ""
for m in s1:
    if ( m != " "):
        mod01 = mod01 + m
 
res = ""
len1 = len(mod01)-1
while(len1 >=0 ):
    res = res + mod01[len1]
    len1 =  len1 -1
 
list01 = set()
def check(mod01,res):
    if(mod01 == res):  
        print("it is a palindrome and is added to list")
        list01.add(text)
    else:
        print("not a palindrome and not added to the list")
check(mod01,res)

print(list01)




         
