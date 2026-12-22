from random import randint
class train:
    def __init__(self, trainno):
        self.trainno = trainno
    def book(self, fro, to):
        print(f"ticket booked in train no: {self.trainno} from {fro} to {to}")
    def getstatus(self):
        print(f"train no: {self.trainno} is running at time.")
    def getfare(self, fro, to):
        print(f"ticket fare in train no: {self.trainno} from {fro} to {to} is {randint(222, 5555)}")
t = train(12842)
t.getfare("puri", "chennai")
t.book("puri", "chennai")
t.getstatus()
