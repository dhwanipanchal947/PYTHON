#1. Write a program to create a set and add elements.
'''
s = set()

s.add(10)
s.add(20)
s.add(30)

print("Set:", s)
'''

#2. Write a program to remove an element from a set.
'''
s = {10, 20, 30, 40}

s.remove(20)

print("Set after removal:", s)
'''

#3. Write a program to find union, intersection, and difference of two sets.
'''
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)

'''

#4. Write a program to check if one set is a subset of another.
'''
a = {1, 2}
b = {1, 2, 3, 4}

print(a.issubset(b))
'''

#5. Write a program to find the maximum and minimum element in a set.
'''
s = {10, 50, 30, 5, 70}

print("Maximum:", max(s))
print("Minimum:", min(s))
'''

#6. Write a program to convert a list with duplicates into a set.
'''
lst = [1, 2, 2, 3, 4, 4, 5]

s = set(lst)

print("Set:", s)
'''

#7. Write a program to check if two sets have common elements.
'''
set1={1,2,3,4,5}
set2={4,5,6,7,8}

print("comman element is : ",set1 & set2)
'''

#8. Write a program to find the symmetric difference of two sets.
'''
a = {1, 2, 3}
b = {3, 4, 5}

print("Symmetric Difference:", a ^ b)
'''

#9. Write a program to remove all elements from a set.
'''
s = {1, 2, 3, 4}

s.clear()

print("Set:", s)
'''

#10. Write a program to iterate through a set using a loop.
'''
s = {10, 20, 30, 40}

for i in s:
    print(i)
'''

#------------extra question---------

'''
a={1,2,3,4,5,6}
b={2,3,4,5,56}


a.add(8)
print(a)

a.update([7,9,0])
print(a)

a.discard(2)
print(a)


a.pop()
print(a)

s=a.union(b)
print(s)


s=a.symmetric_difference(b)
print(s)

'''
