# Break Statement

'''
Whenever the break statement get executed, it immediately terminates the loop and comeout of the loop. 
In this the break statement the loop gets terminated once the total crosses 100.
'''

l1 = [40,10,20,30,90,70,15]
total = 0
for item in l1:
    if total > 100:
        break
    total += item
print(total)

# Output: 190
