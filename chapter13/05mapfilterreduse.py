from functools import reduce
# map example
sqlist = list(map(lambda x: x*x, [1, 2, 3, 4, 5]))
# filter example
even = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6, 7, 8, 9]))
# reduse example
total = reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])
print(sqlist)
print(even)
print(total)
