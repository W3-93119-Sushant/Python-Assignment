#  3. Define a procedure histogram() that takes a list of integers and prints a histogram to the screen. For example, histogram([4, 9, 7]) should print the following:

#    ```
#    4: ****
#    9: *********
#    7: ******
list = [4, 9, 7]

def pri(list):
    for e in list :
            print("*" * e)
pri(list)