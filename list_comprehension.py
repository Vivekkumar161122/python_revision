# List Comprehension
''' List concise way to create list in the python. '''
# Traditional way of doing.
l1 = []
for i in range (1,101):
    l1.append(i)

l1 = [i for i in range(1,101)] # we wrote 3 line of code in one line using list comprehension.
