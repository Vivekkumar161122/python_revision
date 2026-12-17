# Logical Operator

'''
and operator: If one condition is wrong then we do not need to check the another. This is called short circuiting.
'''

a = 10
b = 5
print(a > 8 and b > 4) # True
print(a < 8 and b > 4) # False
print(2 and 7 and 6) # 6,True
print(2 and 0 and 6) # 0,False

======================================================================================================================

'''
or operator: If one condition is right then we do not need to check the another. This is called short circuiting.
'''

a = 10
b = 5
print(a < 8 or b < 6) # False
print(a > 8 or b < 4) # True
print(4 or 9 or 11) # 4,True

========================================================================================================================

'''
not operator
'''

print(not(True)) # False
print(not(False)) # True
print(not(7 and 0 and 9)) # 0,True
