"""
Check if any number entered by the user  is positive, negative, or zero

Check if any  year entered by the user is a leap year

Print how many lowercase letters and uppercase letters are in the string.
String = "HELloworLd"

Count how many spaces in the string
text = "How are you doing?"

Write a program that takes three numbers and prints the largest.

Write a guessing game code. A user tries to guess the number the system generated (1-9). And has 3 lives. If the live is zero. The system should print "game over, you lost". If the number is guessed right it should print 'you guessed right'. If it isn't guessed right, it should print "wrong guess".

Enjoy your weekend ✌✌
"""

#1. Check if any number entered by the user  is positive, negative, or zero

#any number that is less than zero is a negative number

num = int(input('enter a number: '))

if num > 0:
    print('positive integer')
elif num < 0:
    print('negative integer')
elif num == 0:
    print('number is zero')


print() #this is used for creating space in the terminal


#Check if any  year entered by the user is a leap year

#based on the gregorian calendar,the standard mathematical formula to know if 
# a year is a leap year is 
# if the year is divisible by 4 AND
# yEAR is not divisible by 100 OR
#YEAR is divisile by 400


year = int(input('enter a year: '))

if year % 4 == 0 and year % 100 != 100 or year % 400 == 0:
    print('its a leap year')
else:
    print('its not a leap year')

print()


#2. Print how many lowercase letters and uppercase letters are in the string. string = "HELloworLd"



#solution1
rng = "HELltworLd"
lc = 0
uc = 0

for x in rng:
    if x.isupper():
        uc += 1
    elif x.islower():
        lc += 1
   
print(f'lower case letters: {lc}, upper case letters: {uc}')

#sol2
#python is picking the lower case letter l as an upper caseletter
ring = "HELloworLd"
l = 0
u = 0

for x in ring:
    n = x.upper()
    if n in ring:
        u += 1
    else:
        p = x.lower()
        l += 1
   
print(f'lower case letters: {l}, upper case letters: {u}')


#sol3
rin = "HELopworLd"
ll = 0
uu = 0

for x in rin:
    n = x.upper()
    if n in rin:
        uu += 1
    else:
        ll += 1
   
print(f'lower case letters: {ll}, upper case letters: {uu}')


#sol4
string = "HELloworLd"
low = 0
up = 0
tel = 'HEL'

for x in string:
    if x in tel:
        up += 1
    else:
        low += 1
print(f'lower case letters: {low}, upper case letters: {up}')



#3. Count how many spaces in the string, text = "How are you doing?"

#sol 1
text = "How are you doing?"
space = 0
gap = ' ' #ensure to keep a space in the quote ' ' not like this ''

for y in text:
    if gap in y:
        space += 1

print(f'space count: {space}')

#sol2
tex = "How are you doing?"
spac = 0


for y in tex:
    if ' ' in y:
        spac += 1

print(f'space count: {spac}')



#5. Write a program that takes three numbers and prints the largest.

num1 = int(input('enter a number: '))
num2 = int(input('enter a number: '))
num3 = int(input('enter a number: '))

largest = max(num1, num2, num3)
print(f'largest number is: {largest}')


        
"""

6.
Write a guessing game code. A user tries to guess the number the system generated (1-9).
And has 3 lives. If the live is zero. The system should print "game over, you lost". 
If the number 
is guessed right it should print 'you guessed right'. If it isn't guessed right, 
it should print "wrong guess".

"""

#solution    

import random   #inbuilt function for generating random numbers

guess = random.randint(1, 9) #generate a random number between 1 to 9


for p in range(3):
    lives = int(input('enter a number: '))

    if lives == guess:
        print('you guessed right')
        break
    elif lives != guess:
        print('wrong guess')
if p == 2:  #recall p will start counting from 0, 1, 2. which equates 3 chances.so after 3lives, end the game
    print('game over')
    
    
    
    
    
