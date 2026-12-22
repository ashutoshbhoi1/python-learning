class employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"value of a is {cls.a}.")
    @property
    def name(self):
        return f"{self.fname}{self.lname}"
    @name.setter
    def name(self, n):
        self.fname = n.split()[0]
        self.lname = n.split()[1]
obj = employee()
obj.a = 45
print(obj.a) # result: 45
obj.name = "ashutosh bhoi"
print(obj.name)
print(obj.fname, obj.lname)
obj.show() # result: 1. because class method works at class level
