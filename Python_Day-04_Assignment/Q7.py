#  Create a class Distance with two (public) attributes feet and inches. Add custom initializer in it.
#  Now write a function (outside the class), to add two given distance objects. E.g. if d1=3'5" and d2=4'8", then addition method should return 8'1".

class Distance:
    def __init__(self, pfeet,pinches):
        print(" Person object created")
        self.feet = pfeet 
        self.inches = pinches

def add():
    d1 = Distance(3.5,4.8)

