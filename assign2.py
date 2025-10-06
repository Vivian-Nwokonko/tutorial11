"""

Assignment 
Simulate tortoise and hare race. Key things to note.

Starting point is 0km and finish point is 500km

The race will be based on the generation of two random numbers. Check out the random module.

If the summation of the two numbers is an even number, add 5 to tortoise and 10 to hare if it's an odd number add 5 to tortoise and minus 5 from hare. 

Make sure no animal is on a negative km.

Display the position of the animals at each interval.

The first animal to reach the finish line should be declared winner and race should end.

"""

import random

#initialise positions of animals
tortoise = 0
hare = 0
   


for a in range(1, 501):
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    sum = num1 + num2
   


    if sum % 2 == 0:
            tortoise += 5
            hare += 10
 
    else:
            tortoise += 5
            hare -= 5

    # to eliminate negative km
    tortoise = max(0, tortoise)
    hare = max(0, hare)

    # keep track of the current position
    print(f"Step {a}:")
    print(f"  Tortoise is at {tortoise} km ")
    print(f"  Hare is at {hare} km \n")

    if tortoise >= 500 and hare >= 500:
        print("It's a tie! ")
        break
    elif tortoise >= 500:
        print("tortoise is the winner")
        break
    elif hare >= 500:
        print("hare is the winner")
        break

    



  
    
        



   
   
    
    

         


