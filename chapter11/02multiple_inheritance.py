class employee:
    company = "itc"
    name = "default name"
    def show(self):
        print(f"name: {self.name}, company: {self.company}.")
class coder:
    lang = "python"
    def printlang(self):
        print(f"out of all languages here is your language {self.lang}.")
class programmer(employee, coder):
    company = "itc info tech"
    def showlang(self):
        print(f"{self.name} is good with {self.lang} language.")
a = employee()
b = programmer()
b.show()
b.printlang()
b.showlang()

