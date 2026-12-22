class demo:
    a = 10


obj = demo()
print(obj.a)
obj.a = 0
print(obj.a) # output will change
print(demo.a) # Okay, this will print the previous value of 'a' because we didn't change the class variable—instead, we created a separate instance variable for 'obj'.
