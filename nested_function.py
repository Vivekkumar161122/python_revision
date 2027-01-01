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

===========================================================================================================================================================================================================================================

'''
inner function can access the value of the outer function but cannot modify the outer function.
'''

def multiplier(factor):
    def multiply_by(x):
        print(x*factor)
    return multiply_by

double = multiplier(2)
double(7) # output: 14
y = multiplier(9)
y(6)  # output: 54

===========================================================================================================================================================================================================================================

'''
in this there was the outer loop in which there is inner loop defined then non
'''
def outer():
    a = 5
    def inner():
        nonlocal a
        a = a + 1
    
    
