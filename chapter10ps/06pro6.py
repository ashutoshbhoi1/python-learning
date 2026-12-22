# copied from 05pro5.py
from random import randint
class train:
    def __init__(slf, trainno):
        slf.trainno = trainno
    def book(slf, fro, to):
        print(f"ticket booked in train no: {slf.trainno} from {fro} to {to}")
    def getstatus(slf):
        print(f"train no: {slf.trainno} is running at time.")
    def getfare(slf, fro, to):
        print(f"ticket fare in train no: {slf.trainno} from {fro} to {to} is {randint(222, 5555)}")
t = train(12842)
t.getfare("puri", "chennai")
t.book("puri", "chennai")
t.getstatus()
"""
    I converted self to slf
    but nothing happened
    so we actually can use something else instead of self too
"""
