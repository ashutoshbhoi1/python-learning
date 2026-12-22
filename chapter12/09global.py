a = 89
def fun():
    global a # The 'global' keyword allows this function to modify a variable defined outside of it; without 'global', the function treats the variable as a new local variable separate from the global one.
    a = 3
    print(a)
# let's try
fun()
print(a)
# if you comment the line "global a" our main a will not change.
