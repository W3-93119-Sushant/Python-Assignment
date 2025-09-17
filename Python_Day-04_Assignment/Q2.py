# . In following text count occurrence of each letter (irrespective of case). Hint: convert string to same case e.g. text.lower().
#    ```python
#    text = """Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code readability with the use of significant indentation. Python is dynamically typed and garbage-collected. It supports multiple programming paradigms, including structured, object-oriented and functional programming."""
#    ```

text =  """Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code readability with the use of significant indentation. Python is dynamically typed and garbage-collected. It supports multiple programming paradigms, including structured, object-oriented and functional programming."""

para= text.lower()
l1 = list(para)
a= 97 
tot = 0
while(a <= 122):
    alpha = chr(a)
    for i in l1:
        if(i == alpha):
            tot = tot +1
    a = a+1
    print(alpha , " : ", tot)
    tot = 0
    


 