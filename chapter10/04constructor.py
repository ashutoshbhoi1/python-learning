# copied from 01class.py
class employee: # defining the class "employee
    # entering the classbody
    lang = "py" # this is a class attribute
    salary = 120000
    def __init__(self, name, salary, lang): # dunder method which calls automatically
        self.name = name
        self.salary = salary
        self.lang = lang
    def getinfo(self):
        print(self.lang)
    @staticmethod
    def greet():
        print("hello")
e1 = employee("ashutosh", 1200000, "js") # creating a object
e1.getinfo()
employee.greet()
print(e1.name, e1.lang, e1.salary)

e2 = employee("chaitanya", 1200000, "php")
print(e2.name, e2.lang, e2.salary)
