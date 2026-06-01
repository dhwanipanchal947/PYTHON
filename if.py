
# 1.Check Even or Odd Number: Write a program to input an integer and determine whether it is even or odd using if-else statements.
'''
a = int(input("Enter any number:"))

if a%2==0:
    print("your entered number is even")
else:
    print("your numner is odd")
'''

#2 Positive, Negative, or Zero: Write a program to input a number and check if it's positive, negative, or zero using if-else statements.

'''a= int(input("Enter a number:"))

if a>0:
    print(a,"is positive number")
elif a<0:
    print(a,"is negative number")
else:
    print("your number is zero")'''



#3 Grading System: Create a program that takes a student's score as input and assigns a grade (A, B, C, D, or F) based on predefined criteria using if-else statements.
'''
marks = int(input("enter your exam marks:"))

if marks<0 or marks>100:
    print("please enter a marks between 0 and 100")
elif marks>=90:
    print("a grade")
elif marks >= 70:
    print ("b grade")
elif marks >= 60:
     print ("c grade")
elif marks >= 60:
     print ("d grade")
else:
    print("you are fail")'''




#4 Determine the Largest of Three Numbers: Write a program to input three numbers and find the largest among them using if-else statements. 
'''
num1 = int(input("enter a number 1:"))
num2 = int(input("enter a number 2:"))
num3 = int(input("enter a number 3:"))

if num1>num2 and num1>num3:
    print(num1 , "is larger than", num2, "and", num3)
elif num2>num3 and num2>num1:
    print(num2 , "is larger than", num1, "and", num3)
else:
    print(num3 , "is larger than", num2, "and", num1)
'''




#5 Vowel or Consonant: Create a program to check whether an input character is a vowel or a consonant using if-else statements.
'''
vowel = ('a','e','i','o','u')

a = input("enter any character:")

if a in vowel:
    print("your character is vowel")
else:
    input("your character is not vowel")
'''


#6  Check for a Valid Triangle: Develop a program to check whether a set of three numbers can form a valid triangle based on the triangle inequality theorem using if-else statements.
'''
a=int(input("enter a side 1 : "))
b=int(input("enter a side 2 : "))
c=int(input("enter a side 3 : "))

if a+b>c and a+c>b and b+c>a :
    print("valid triangle")
else:
    print("not valid triangle")

'''


#7 Month Name from Number: Write a program that takes a month number (1-12) as input and prints the corresponding month's name using if-else statements.
'''
num = int(input("enter a month number : "))

if num  == 1:
    print("JANUARY")
elif num  == 2:
    print("feb")
elif num  == 3:
    print("march")
elif num  == 4:
    print("april")
elif num  == 5:
    print("may")
elif num  == 6:
    print("jun")
elif num  == 7:
    print("July")
elif num  == 8:
    print("aug")
elif num  == 9:
    print("sep")
elif num  == 10:
    print("auctomber")
elif num  == 11:
    print("november")
elif num  == 12:
    print("december")

'''



#8 Simple Calculator: Create a simple program to perform basic arithmetic operations (addition, subtraction, multiplication, division) based on user input using if-else statements
'''
a=int(input("enter a number : "))
b=int(input("enter a number : "))
op=input("enter a operator : ")

if op == "+" :
    print("sum :",a+b)
if op == "-" :
    print("sum :",a-b)
if op == "*" :
    print("sum :",a*b)
if op == "/" :
    print("sum :",a/b)

'''


'''------     EXTRA    -----'''


'''
a= int(input("Enter a number:"))

if a>0:
    print(a,"is positive number")
elif a<0:
    print(a,"is negative number")
else:
    print("your number is zero")
    '''


'''
age =int(input("enter your age:"))

if age >= 18 :
    print("you are an adult.")
else:
    print("you are a minor")
    '''

      