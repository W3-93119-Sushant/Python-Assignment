# 6. Write a function translate() that will translate a text into "rövarspråket" (Swedish for "robber's language"). That is, double every consonant and place an occurrence of "o" in between. For example, translate("this is fun") should return the string "tothohisos isos fofunon".


text = "this is fun"
res = ''
num = 0
def  translate(text):
    for alpha in text:
         
        if ('a' ==  alpha or 'e' == alpha or 'i' == alpha or 'o'== alpha or 'u' == alpha):
            global res
            res = res + alpha           
        elif " " == alpha:
                res =res + " "     
        else:
            global num
            res = res + alpha
            print("alpha : " , res )
            print("num : ", num)
            num = num +1
            if(num <= 2):
                res = res + 'O'
                res = res + alpha
                   
            if(num ==2):
                num = 0    
           

        
print("res : " , res)


translate(text)

