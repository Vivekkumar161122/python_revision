# Continue Statement
'''
It is used to stop the current iteration and jump to the next iteration.
It doesn't terminate the loop
'''
l1 = [1,5,11,10,15,17]
for item in l1:
  if item %5 == 0:
    continue
  print(item)

'''
Output: 
1
11
17

'''
