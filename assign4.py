import random #for generating random numbere
from time import sleep #for making the race to run at a space, 5sec

# Initial positions
tortoise_pos = 0
hare_pos = 0
finish_line = 500

print("🏁 Starting the Tortoise and Hare race! First to 500km wins!\n")

# Use a for loop with a high range to simulate multiple steps
for step in range(1, 10000):  # Arbitrary large number of steps
    # Generate two random numbers
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    total = num1 + num2

    # Apply movement rules
    if total % 2 == 0:
        tortoise_pos += 5
        hare_pos += 10
    else:
        tortoise_pos += 5
        hare_pos -= 5

    # Prevent negative positions
    tortoise_pos = max(0, tortoise_pos)
    hare_pos = max(0, hare_pos)

    # Display the current position
    print(f"Step {step}:")
    print(f"  Tortoise is at {tortoise_pos} km 🐢")
    print(f"  Hare is at {hare_pos} km 🐇\n")

    # Check for winner
    if tortoise_pos >= finish_line and hare_pos >= finish_line:
        print("It's a tie! Both animals reached the finish line at the same time! 🟰")
        break
    elif tortoise_pos >= finish_line:
        print("🏆 The Tortoise wins the race! Slow and steady wins the race! 🐢")
        break
    elif hare_pos >= finish_line:
        print("🏆 The Hare wins the race! Speedy bunny for the win! 🐇")
        break
