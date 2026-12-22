# copied from 01class.py
class employee: # defining the class "employee
    # entering the classbody
    lang = "py" # this is a class attribute
    salary = 120000
    def getinfo(self):
        print(self.lang)
    @staticmethod
    def greet():
        print("hello")
e1 = employee() # creating a object
e1.name = "ashutosh" #  this is an instance attribute
e1.lang = "js" #  It will create an instance attribute for this object instead of replacing the class attribute.
e1.getinfo()
employee.greet()
print(e1.name, e1.lang, e1.salary)

e2 = employee()
e2.name = "chaitanya"
print(e2.name, e2.lang, e2.salary)
