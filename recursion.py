'''
Whenever a function calls itself it is called recursion.
That function is called recursive function
'''

def fun(n):
    if n > 0:
        print(n)
        fun(n - 1)
        print(n)
fun(10)

'''
Output:
10
9
8
7
6
5
4
3
2
1
1
2
3
4
5
6
7
8
9
10

'''
