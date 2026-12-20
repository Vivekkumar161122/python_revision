# Match Case: matches the pattern and once the pattern matches it doesn't check the another. It will stop the comparing.

point = (1,2)
match point:
    case (1,2):
        print("Hello")
    case (x,2):
        print(x)
    case (1,y):
        print(y)

'''
Output: Hello
'''
