'''
global variables are the variables which are defined and they can be accessed anywhere in the program that is brought outside and inside the function.
'''

a = 100 # this is a global variable
def demo():
    a = 1000 # this is a local variable
    print(a)

demo() # 1000
print(a) # 100

=================================================================================================================================================================

d = 100
def fun():
    global d
    d = d + 500

print(d) # 100
fun()
print(d) # 600
