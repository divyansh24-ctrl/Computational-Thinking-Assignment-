# int variable
num = 85
print(id(num))
num += 5
print(id(num))

# float variable
Fnum = 60.2
print(id(Fnum))
Fnum += 20.2
print(id(Fnum))

# String Variable
name = "Divyansh"
print(id(name))
name += " Sharma"
print(id(name))

# List
lst = [1, 2, 3]
print(f"ID of lst before change: {id(lst)}")
lst = [4, 5, 6]
print(f"ID of lst after change: {id(lst)}")

# Dictionary
d = {'a': 1, 'b': 2}
print(f"ID of d before change: {id(d)}")
d = {'c': 3, 'd': 4}
print(f"ID of d after change: {id(d)}")

# Tuple
t = (1, 2, 3)
print(f"ID of t before change: {id(t)}")
t = (4, 5, 6)
print(f"ID of t after change: {id(t)}")

# Set
s = {1, 2, 3}
print(f"ID of s before change: {id(s)}")
s = {4, 5, 6}
print(f"ID of s after change: {id(s)}")