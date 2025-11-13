# Class to take input and print
class IOString():
    def __init__(self):
        self.str1 = " "
    def inp(self):
        self.str1 = (str(input("Enter a string: ")))
    def pri(self):
        print("The string is", self.str1.upper())

obj = IOString()

obj.inp()
obj.pri()