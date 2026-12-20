# Match Case
'''
It is similar to switch in other programming languages which is used to match pattern.
'''

day = "Monday"
match day:
    case "Sunday":
        print("weekend")
    case "Monday":
        print("First day")
    case " ":
        print("Other day")

# Output: First Day
