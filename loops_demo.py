
print("="*50)
print("1. FOR LOOP: Print Numbers 1-100")
print("="*50)

print("\nPrinting numbers 1 to 100:")
for num in range(1, 101):
    
    print(num, end=" ")
   
    if num % 10 == 0:
        print()

print("\n")

print("="*50)
print("2. WHILE LOOP: Countdown Timer")
print("="*50)

print("\nCountdown from 10 to 1:")
countdown = 10
while countdown > 0:
    print(f"{countdown}...")
    countdown -= 1  

print("🎯 Blastoff!\n")

print("Countdown from 5 to 1:")
timer = 5
while timer >= 1:
    print(f"Time remaining: {timer} seconds")
    timer = timer - 1

print("⏱️  Time's up!\n")

print("="*50)
print("3. BREAK AND CONTINUE STATEMENTS")
print("="*50)

print("\nUsing BREAK - Print until we find 5:")
for i in range(1, 11):
    if i == 5:
        print(f"Found {i}! Breaking out of loop...")
        break  
    print(f"Number: {i}")

print()

print("Using CONTINUE - Skip even numbers:")
for i in range(1, 11):
    if i % 2 == 0:
        print(f"Skipping even number: {i}")
        continue  
    print(f"Processing odd number: {i}")

print()

print("While loop with BREAK - Search for number:")
search_num = 7
count = 1
while True:  
    if count == search_num:
        print(f"✅ Found {search_num}! Exiting loop.")
        break
    print(f"Searching... current count: {count}")
    count += 1

print()

print("="*50)
print("4. ITERATE OVER STRING CHARACTERS")
print("="*50)

print("\nMethod 1 - Character by character:")
word = "PYTHON"
for char in word:
    print(char, end=" ")
print("\n")

print("Method 2 - With index position:")
phrase = "Hello"
for index, char in enumerate(phrase):
    print(f"Position {index}: '{char}'")

print()

print("Method 3 - Reverse iteration:")
text = "Programming"
for char in reversed(text):
    print(char, end="")
print("\n")

print("Method 4 - Count specific characters:")
sentence = "Python Programming"
vowel_count = 0
for char in sentence.lower():
    if char in "aeiou":
        vowel_count += 1
        print(f"Vowel found: {char}")

print(f"Total vowels: {vowel_count}\n")

print("="*50)
print("5. GENERATE MULTIPLICATION TABLE")
print("="*50)


print("\nMultiplication Table of 5:")
number = 5
for i in range(1, 11):
    result = number * i
    print(f"{number} × {i} = {result}")

print()

print("Complete Multiplication Table (1-5):")
print("-" * 30)
for row in range(1, 6):
    for col in range(1, 6):
        result = row * col
        print(f"{result:3}", end=" ")  
    print() 
print()
print("="*50)
print("6. RANGE WITH STEPS")
print("="*50)

print("\nEven numbers (0 to 20, step 2):")
for num in range(0, 21, 2):
    print(num, end=" ")
print("\n")


print("Numbers by 5s (0 to 50, step 5):")
for num in range(0, 51, 5):
    print(num, end=" ")
print("\n")


print("Countdown (100 to 0, step -10):")
for num in range(100, -1, -10):
    print(num, end=" ")
print("\n")

print("Odd numbers (1 to 20, step 2):")
for num in range(1, 21, 2):
    print(num, end=" ")
print("\n")

print("Reverse alphabet simulation (26 to 1, step -2):")
for num in range(26, 0, -2):
    print(num, end=" ")
print("\n")


print("="*50)
print("7. COMBINING LOOPS WITH CONDITIONS")
print("="*50)

print("\nFind Prime Numbers (2-20):")
for num in range(2, 21):
    is_prime = True
    for divisor in range(2, num):
        if num % divisor == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{num} is prime")

print()


print("Sum of numbers divisible by 3 (1-30):")
total = 0
for num in range(1, 31):
    if num % 3 == 0:
        total += num
        print(f"{num} is divisible by 3, running total: {total}")

print(f"Final sum: {total}\n")


print("Pattern generation (pyramid):")
for row in range(1, 6):
    for col in range(1, row + 1):
        print("*", end=" ")
    print()

print()


print("Find first number divisible by both 3 and 5:")
num = 1
while True:
    if num % 3 == 0 and num % 5 == 0:
        print(f"✅ Found: {num} is divisible by both 3 and 5")
        break
    num += 1
    if num > 100:  
        print("No number found within range")
        break

print()


print("="*50)
print("8. PRACTICAL EXAMPLE: INTERACTIVE LOOP")
print("="*50)

try:
    user_input = input("\nEnter a number to generate multiplication table (1-10): ")
    
  
    if user_input.isdigit():
        table_num = int(user_input)
        
       
        if 1 <= table_num <= 10:
            print(f"\nMultiplication Table of {table_num}:")
            for multiplier in range(1, 11):
                product = table_num * multiplier
                print(f"{table_num} × {multiplier:2} = {product:3}")
        else:
            print("❌ Please enter a number between 1 and 10")
    else:
        print("❌ Please enter a valid number")
except ValueError:
    print("❌ Invalid input!")

print("\n" + "="*50)
print("Loops Demonstration Complete!")
print("="*50)
