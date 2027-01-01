def A(n):
    if n > 1:
        print(n)
        B(n - 1)

def B(n):
    if n > 1:
        print(n)
        A(n - 1)
A(5)

'''
output:
5
4
3
2

'''
