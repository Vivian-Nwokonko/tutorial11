#Assignment....
#1) using python code, display how many time "p" appeared in the word opportunity 
#2) take age from the user and determine if user is eligible to vote. If eligible, tell user he is eligible. If not, tell user how many years it will take him to be eligible 
#3) write a python code that will collect value from the user. If the value is divisible by 3 print "FIZZ" if it's divisible by 5 print "BUZZ" if it's divisible by both 5 and 3 print "FIZZ_BUZZ"
#4) write a code to check if any value collected by the user is a letter or a number. If it's a number check if it's an even or odd number if it's a letter check if it's a vowel, consonant or last letter of the alphabet 
#5) write a code to determine if any two words entered by the user is an anagram 
#6) write a code to check speed of a driver. If the speed is 70km and below, print "speed is good" if it's above 70 print "license suspended" and display how many points the driver would be charged. Charge is 5points for every km above 70
#7) write a python program that takes input from the user and print out the reversed input 
#8) differentiate between debugging and testing....

#Answers
#1

to = 'opportunity'

print(to.count('p'))

#2

user =int (input('enter user age: '))


if user >= 18:
     print('user is eligible')
else:
     red = 18 - user
     print(f'it will take you {red} years to vote')



#3

val =int(input('enter a number:'))

if val % 3 == 0 and val % 5 == 0:
     print('FIZZ_BUZZ')
elif val % 3 == 0:
     print('FIZZ')
elif val % 3 == 0:
     print('BUZZ')
else:
     print('not divisible by 3 or 5')


#4

 
#wrong solving
nad = int(input('enter a number: '))

if nad % 2 == 0:
     print('its an even number')
else:
     print('is an odd number')


letter = input("Enter letter: ")
vowels = ["a", "e", "i", "o", "u"]
consonants = ["b", "c", "d", "g", "h", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]

if letter in vowels:
    print("is a vowel")
elif letter in consonants and letter == 'z':
    print("is the last letter of the alphabet")
elif letter in consonants:
    print("is a consonant")
else:
    print("No idea where it belongs")



#5



#6

speed = int(input('Enter the driver speed in km:'))

if speed <= 70:
     print('speed is good')


elif speed > 70:
     charge = (speed - 70) * 5
     print(f'liscence suspended and you will be charged {charge}points ') 
     

#7
#8
#Testing is the process of identifying defffects or errors in the software system WHILE
#Debugging is the process of fixing those defects or errors that affect the working of software





