#1. Write a program to create a dictionary of 5 students with marks and print it.
'''
students = {
    "Amit": 80,
    "Ravi": 75,
    "Neha": 90,
    "Priya": 85,
    "Kiran": 70
}

print(students)
'''

#2. Write a program to access, add, update, and delete elements in a dictionary.
'''
d = {"A": 10, "B": 20}

print(d["A"])

d["C"] = 30
d["B"] = 50

del d["A"]

print(d)
'''

#3. Write a program to sort a dictionary by keys.
'''
d = {"c": 3, "a": 1, "b": 2}

for k in sorted(d):
    print(k, d[k])
'''

#4. Write a program to sort a dictionary by its values.
'''
d = {"A": 50, "B": 20, "C": 40}

sorted_dict = sorted(d.items(), key=lambda x: x[1])

print(sorted_dict)
'''

#5. Write a program to merge two dictionaries.
'''
d1 = {"A": 10, "B": 20}
d2 = {"C": 30, "D": 40}

d1.update(d2)

print(d1)
'''

#6. Write a program to count character frequency in a string using a dictionary.
'''
s = "hello"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)
'''

#7. Write a program to find the maximum and minimum values in a dictionary.
'''
d = {"A": 10, "B": 50, "C": 20}

print("Maximum:", max(d.values()))
print("Minimum:", min(d.values()))
'''

#8. Write a program to check if a key exists in a dictionary.
'''
d = {"A": 10, "B": 20}

key = "A"

if key in d:
    print("Key exists")
else:
    print("Key not found")
'''

#9. Write a program to reverse a dictionary (keys → values, values → keys).
'''
d = {"A": 10, "B": 20}

rev = {v: k for k, v in d.items()}

print(rev)
'''

#10. Write a program to sum all values in a dictionary.
'''
d = {"A": 10, "B": 20, "C": 30}

print("Sum =", sum(d.values()))
'''

#--------extra question-------------
'''
disc={"name":"dhwani","age":23,"course":"python"}

print(disc)

print(disc.get("age"))
disc["course"]="data sci"

print(disc)

disc.pop("age")
print(disc) 



print(disc.keys())
print(disc.values())
print(disc.items())

print(disc.get("name","age"))
'''

'''
dict={
    "name" : "dhwani",
    "age" : 20
}

dict["city"] = "ahmedabad" 
dict["age"] = 19

dict.pop("city")
print(dict)
'''
