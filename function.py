#1. Create a function to print Hello to a person whose name is passed in argument.
'''
def greet(name):
    return {"name" : name}
print(greet(input("ent a name:")))
'''

#2. Create a function for calculator.
'''
def calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b
    else:
        return "Invalid Operator"

print(calculator(10, 5, '+'))
print(calculator(10, 5, '-'))
print(calculator(10, 5, '*'))
print(calculator(10, 5, '/'))
'''

#3. Write a function to find factorial.
'''
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print("Factorial =", factorial(5))
'''

#4. Write a function that finds the nth largest number in an array.
'''
def nth_largest(arr, n):
    arr.sort(reverse=True)
    return arr[n - 1]

numbers = [10, 50, 30, 20, 40]

print("2nd Largest =", nth_largest(numbers, 2))
'''

#5. Write a function that finds the longest word in a given string.
'''
def longest_word(sentence):
    words = sentence.split()
    return max(words, key=len)

text = "Python programming language is powerful"

print("Longest Word:", longest_word(text))
'''

#6. Write a function that takes a string and counts the number of vowels in it.
'''
def count_vowels(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count += 1
    return count

print("Vowels =", count_vowels("Hello World"))
'''

#-----extra--------------
'''
def totle(*num):
    return (num)
print(totle(22,24,25,26,3,7,5,8,5,9,65,9))
'''

'''
def info(**kwargs):
    for key , value in kwargs.items():
        print(f"my {key} is {value}")
info(name="alice",age=30,city="new york")
'''
'''
def greet(dhwani):
    return ("hello" {name} )
print(greet())
'''
