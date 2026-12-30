'''
why this thing happened is because even if 'c' was a missing key it still retuns the output 10 because it is the default value.
'''

d1 = {"a": 1, "b": 2}
x = d1.pop('c', 10)
print(x) # output: 10
