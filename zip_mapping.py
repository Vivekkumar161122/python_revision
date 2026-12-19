# Zip mapping
'''
zip ony map till all have the required iterable values.
'''
l1 = [10,20,30,40,50]
t1 = (60,70,80)
s1 = "Virat"
for a,b,c in zip (l1,t1,s1):
  print(a,b,c)

'''
Output: 
10  60  V
20  70  i
30  80  r
'''
