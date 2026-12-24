'''
we have to pass the iterable object because only in iterable object the multiple values can be passed.
'''

l1 = [10,20,30]
l1.extend("abc")
print(l1) # Output: [10, 20, 30, 'a', 'b', 'c']

==============================================================================================================================================================================================

l1 = [10,20,30]
l1.extend("abc")
l1.extend([70,80,90])
print(l1) # output: [10, 20, 30, 'a', 'b', 'c', 70, 80, 90]
