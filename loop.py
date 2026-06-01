
'''for i in range(1,6,1):
    print(i)'''

'''
for i in range (6,0,-1):
    print(i)'''


# 1.Print 1 to 10 numbers.
'''
for i in range(1,11):
    print(i)
    '''

#2. Print even/odd numbers between 20 to 40.
'''
for i in range(20,40,1):
    if i % 2 == 0:
        print("even",i)
    else:
        print("odd",i)
'''

#3.Print numbers divisible by 3 between 15 to 85.
'''print("number divisble by 3")
for i in range (15, 86, 1):
    if i%3==0:
        print(i)
'''
#4.Print the numbers divisible by 3 and 5.
'''
for i in range (1,101,1):
    if i%3==0 and i%5==0:
        print(i)
'''

#5.Print table
'''
num = int(input("enter a num for table: "))
for i in range(1,11):
    print(num ,"*" ,i ,"=" ,num*i)
'''

#6.Print fizzbuzz. If the number is divisible by 3 print fizz. If the number is divisible by 5 print buzz and if number is divisible by 3 and 5 Print fizzbuzz.
'''
num=int(input("ent a num :"))
if num%3==0 and num%5==0:
    print("FIZZbuzz")
elif num%5==0:
    print("BUZZ")
elif num%3==0:
    print("FIZZ")

'''

#7.Print Reverse numbers from 10 to 1.
'''
for i in range(10,1,-1):
    print(i)
'''

#8.Print factorial of a number.
'''
num = int(input("Enter a number: "))

factorial = 1

if num < 0:
    print("Factorial does not exist for negative numbers.")
elif num == 0:
    print("Factorial of 0 is 1")
else:
    for i in range(1, num + 1):
        factorial *= i

    print(f"Factorial of {num} is {factorial}")
'''

#9.Add 2 to all the numbers divisible by 3 from 1 to 20.
'''
for i in range(1,21):
    if i % 3==0:
        print("number divisible by 3 is :",i+2)
'''

#10.Print even if the number is even and odd if the number is odd from 1 to 20.
'''
for i in range(1,21):
    if i % 2==0:
        print("even",i)
    else:
        print("odd",i)
'''

#11.Sum of numbers from 1 to 10
'''
sum = 0

for i in range(1, 11):
    sum += i

print("Sum =", sum)
'''

#12. Print sum of even numbers from 1 to 10.
'''
sum=0

for i in range(1,11):
    if i %2== 0:
        sum +=i
print("sum of even num",sum)
'''

#13.Print multiplication of odd numbers from 10 to 20.
'''
mul =1
for i in range(10,21):
    if i %2 !=0:
        mul*=i
print("multiplication= ",mul)
'''

#14.Print multiplication of numbers divisible by 5 from 1 to 40.
'''
mul = 1
for i in range(1,41):
    if i % 5 == 0:
        mul = mul*i
print("number is :",mul)
'''

#15. Print the square of numbers from 1 to 20
'''
for i in range(1,21):
    print(i,"square is :",i*i)
    '''

#16. Find the factors of a given number
'''
num = int(input("Enter a number: "))

print("Factors of", num, "are:")

for i in range(1, num + 1):
    if num % i == 0:
        print(i)
'''

#17. Check whether a number is prime or not
'''
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a Prime Number")
            break
    else:
        print(num, "is a Prime Number")
else:
    print(num, "is not a Prime Number")
    '''

#18. Fibonacci Series in Python
'''
n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    
    c = a + b
    a = b
    b = c
    '''