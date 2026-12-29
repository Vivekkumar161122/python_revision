'''
1. Duplicate data is not allowed
2. No indexing
3. Not Ordered (Unordered)
4. No Slicing
5. Immutable
6. Only Immutable objects are allowed
7. It cannot use update method
'''


a = frozenset({10,20,"Hello"})
print(type(a))
# Output: <class,frozenset>
