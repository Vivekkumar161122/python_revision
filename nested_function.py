'''
Nested function is a function which is defined inside another function. The outer function can be call the inner function.
The inner function can access the variable and argument of outer function.
'''

def outer():
    a = 10
    b = 5
    def inner():
        print(a,b) 
    inner()
outer() # output: 10,5

==========================================================================================================================================================================================================================================

'''
the inner fucntion remembers the values of outer function which is called as closure property
'''
def varun():
    x = 5
    def piyush():
        print(x)
    return piyush
a = varun()
print(a()) # 5

