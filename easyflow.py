#Create class with a destructor
class Employee():

    def __init__(self):
        print("Employee created..")
    def __del__(self):
        print("Destructor Called..")

def Create_obj():
    print("Making an object...")
    obj = Employee()
    print("Function end...")
    return obj

print("Start of the Create_obj function...")
obj = Create_obj()
print("Program Ends..")