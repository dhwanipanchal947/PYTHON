#1. Find the length of a tuple
'''
t = (10, 20, 30, 40)

print("Length =", len(t))
'''

#2. Convert a tuple into a list and vice versa
'''
t = (10, 20, 30)

lst = list(t)
print("List =", lst)

t2 = tuple(lst)
print("Tuple =", t2)
'''

#3. Find the index of an element in a tuple
'''
t = (10, 20, 30, 40)

print("Index of 30 =", t.index(30))
'''

#4. Check if an element exists in a tuple
'''
t = (10, 20, 30, 40)

x = int(input("Enter element: "))

if x in t:
    print("Element exists")
else:
    print("Element not found")
'''

#5. Concatenate two tuples
'''
t1 = (1, 2, 3)
t2 = (4, 5, 6)

t3 = t1 + t2

print(t3)
'''

#6. Find maximum and minimum element in a tuple
'''
t = (10, 5, 25, 2, 50)

print("Maximum =", max(t))
print("Minimum =", min(t))
'''

#7. Count occurrences of an element in a tuple
'''
t = (1, 2, 3, 2, 4, 2)

print("Count of 2 =", t.count(2))
'''

#8. Unpack a tuple into variables
'''
t = (10, 20, 30)

a, b, c = t

print(a)
print(b)
print(c)
'''

#9. Sort a tuple of numbers
'''
t = (50, 20, 10, 40, 30)

sorted_t = tuple(sorted(t))

print(sorted_t)
'''

#10.Write a program to find repeated elements in a tuple.
'''
t = (1, 2, 3, 2, 4, 5, 1)

repeated = []

for i in t:
    if t.count(i) > 1 and i not in repeated:
        repeated.append(i)

print("Repeated Elements:", repeated)
"------sort() khali list mate che jyare sorted()badha ma vapray---"
'''
