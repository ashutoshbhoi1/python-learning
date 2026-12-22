class calculator:
    def __init__(self, n):
        self.n = n
    def square(self):
        print(f"square of {self.n} is {self.n**2}.")
    def cube(self):
        print(f"cube of {self.n} is {self.n**3}")
    def squareroot(self):
        print(f"square root of{self.n} is {self.n**(1/2)}.")
c = calculator(4)
print(c.n)
c.square()
c.cube()
c.squareroot()
