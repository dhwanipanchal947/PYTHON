#1. Count vowels and consonants in a string.
'''
s = input("Enter string: ")

vowels = consonants = 0

for ch in s.lower():
    if ch.isalpha():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels =", vowels)
print("Consonants =", consonants)
'''

#2. Remove all spaces from a string.
'''
s = input("Enter string: ")

print(s.replace(" ", ""))
'''

#3. Reverse each word in a string.
'''
s = input("Enter string: ")

words = s.split()

result = " ".join(word[::-1] for word in words)

print(result)
'''

#4. Find the frequency of each character in a string.
'''
s = input("Enter string: ")

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

print(freq)
'''

#5. Check if two strings are anagrams.
'''
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")
'''

#6. Replace all occurrences of a character in a string.
'''
s = input("Enter string: ")

old = input("Character to replace: ")
new = input("New character: ")

print(s.replace(old, new))
'''

#7. Find the longest word in a sentence.
'''
s = input("Enter sentence: ")

words = s.split()

print("Longest word:", max(words, key=len))
'''

#8. Count the number of words in a string.
'''
s = input("Enter string: ")

print("Words:", len(s.split()))
'''

#9. Remove duplicate characters from a string.
'''
s = input("Enter string: ")

result = ""

for ch in s:
    if ch not in result:
        result += ch

print(result)
'''

#10. Find all substrings of a given string
'''
s = input("Enter string: ")

for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        print(s[i:j])
'''

#----------extra-------------
'''
str="my name is dhwani panchal . hello dhwani panchal"

print(str.upper())
print(str.lower())
print(str.title())
print(str.split())
print(str.replace("tirth","tanuj"))
print(str.count("t"))
print(str.find("hello"))
print(str.strip())
print(str.startswith("my"))
print(str.endswith("panchal"))

'''

'''
words=["tirth","panchal"]
print("____".join(words))
'''


