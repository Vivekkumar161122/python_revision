'''
Local variables are the variables which are defined inside any function and they belong to that function.
They can be accessed inside the function only.
'''
def fun(): 
  a = 10
  print(a) 

fun() #10  
print(a)  # This will raise an error because 'a' is a local variable and cannot be accessed outside the function.
