
#1. Print all even and odd numbers from a list
'''
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("even  numbers:")
for i in numbers:
    if i % 2 == 0:
        print(i)

print("odd numbers:")
for i in numbers:
    if i % 2 != 0:
        print(i)
'''

# 2. Print all vowels from the list
"""
letters = ['a', 'b', 'e', 'g', 'i', 'k', 'o', 'u']
print("Vowels in the list are:")

for i in letters:
    if i in ['a', 'e', 'i', 'o', 'u']:
        print(i)
"""

#3. Sum of elements in a list
'''
lst = [10, 20, 30, 40]

total = sum(lst)

print("Sum =", total)
'''

#4. Find minimum and maximum elements from the list
'''
lst = [10, 5, 25, 2, 50]

print("Minimum =", min(lst))
print("Maximum =", max(lst))
'''

#5. Reverse a list using a for loop.
'''
lst = [1, 2, 3, 4, 5]

rev = []

for i in range(len(lst)-1, -1, -1):
    rev.append(lst[i])

print(rev)
'''

#6. Search a specific element and return its index
'''
lst = [10, 20, 30, 40, 50]

x = int(input("Enter element: "))

if x in lst:
    print("Index =", lst.index(x))
else:
    print("Element not found")
'''

#7. Find sum and average of elements in a list
'''
lst = [10, 20, 30, 40, 50]

s = sum(lst)
avg = s / len(lst)

print("Sum =", s)
print("Average =", avg)
'''

#8. Find the second largest number in a list
'''
lst = [10, 50, 30, 70, 60]

lst.sort()

print("Second Largest =", lst[-2])
'''

#9. Remove duplicates from a list
'''
lst = [1, 2, 2, 3, 4, 4, 5]

new_list = list(set(lst))

print(new_list)
'''

#"-----------extra question----------"
'''
a =[5,2,23,4,2,4, 1.655]


print (a[0])

a.append(3)
print(a)

c= a.count(2)
print(c)
d=a.index("tirth")
print(d)

a.insert(3,34)
print(a)

a.sort(reverse=True)
print(a)


a.reverse()
print(a)
'''

'''
list=[1,2,3,4,5,6,7,8,9]

a=int(input("ent a number : "))

if a in list :
    print("found index",list.index(a))
else:
    print("not found")
    '''