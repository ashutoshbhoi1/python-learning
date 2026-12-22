class employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"value of a is {cls.a}.")
obj = employee()
obj.a = 45
print(obj.a) # result: 45
obj.show() # result: 1. because class method works at class level
