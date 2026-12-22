try:
    with open("file1.txt") as f1, open("file2.txt") as f2, open("file3.txt") as f3:
        print(f"{f1.read()}\n{f2.read()}\n{f3.read()}")
except Exception as e:
    print("something went wrong.")
print("thank you.")
