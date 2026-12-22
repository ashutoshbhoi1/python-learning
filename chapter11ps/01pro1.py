class twodvector:
    def __init__(self, i, j):
        self.i = i
        self.j = j
    def show(self):
        print(f"vector is {self.i}i + {self.j}j")
class threedvector(twodvector):
    def __init__(self, i, j, k):
        super().__init__(i, j)
        self.k = k
    def show(self):
        print(f"vector is {self.i}i + {self.j}j + {self.k}k")
v1 = twodvector(2, 4)
v2 = threedvector(2, 4, 6)
v1.show()
v2.show()
