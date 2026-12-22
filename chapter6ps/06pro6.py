marks = int(input("enter your marks.\n"))
grade =  ""
if (marks >= 90) and (marks <= 100):
    grade = "ex"
elif (marks >= 80) and (marks < 90):
    grade = "a"
elif (marks >= 70) and (marks < 80):
    grade = "b"
elif (marks >= 60) and (marks < 70):
    grade = "c"
elif (marks >= 50) and (marks < 60):
    grade = "d"
else:
    grade = "f"
print(f"your grade is {grade}.")
