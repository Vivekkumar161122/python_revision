# Break Statement

l1 = [40,10,20,30,90,70,15]
Total = 0
for item in l1:
    if Total > 100:
        break
    Total += item
print(Total)

# Output: 190
