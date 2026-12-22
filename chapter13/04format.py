text1 = "{} is a good {}".format("Ashutosh", "boy")
print(text1)

# We can also do this using indexing.
text2 = "{0} is a good {1}".format("Ashutosh", "boy")
print(text2)
# We can also do this using reverse indexing, and because of the numbers used, it will flip the order and print the output in reverse.
text3 = "{1} is a good {0}".format("Ashutosh", "boy")
print(text3)
