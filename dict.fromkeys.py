students = ["Varun", "Virwani", "john", "Doe" ]

x = dict.fromkeys(students)
print(x)
#{"Varun": None, "Virwani": None, "john": None, "Doe": None}

y = dict.fromkeys(students,0)
print(y)
#{"Varun": 0, "Virwani": 0, "john": 0, "Doe": 0}

z = dict.fromkeys("ABC")
print(z)
#{"A": None, "B": None, "C": None}



