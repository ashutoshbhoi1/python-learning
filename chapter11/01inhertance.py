class employee:
    company = "itc"
    def show(self):
        print(f"name: {self.name}, salary: {self.salary}.") # This method prints name and salary, which are not defined inside the class yet, so we must set them manually after creating the object or define them using __init__.
class programmer (employee):
    company = "itc info tech"
    def showlang(self):
        print(f"{self.name} is good with {self.lang}.")  # "This method prints name and lang, which do not exist as object attributes yet, so we need to create them after making the object or define them inside __init__—and if we also want to call the show method of the parent (Employee) class, we will need to set salary as well."
a = employee()
a.name = "ashutosh"
a.salary = 120000
b = programmer()
b.name = "chaitanya"
b.salary = 120000
b.lang = "python"
a.show()
print(a.company)
b.show()
print(b.company)
b.showlang()

