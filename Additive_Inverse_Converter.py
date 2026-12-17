Question (Problem Statement)
Opposite Number
Write a Python program that takes a number (integer or float) from the user and returns its opposite (additive inverse):
If the input is positive, return it as negative (1 → -1, 14 → -14).
If the input is negative, return it as positive (-34 → 34).
If the input is 0, return 0.
Keep asking for numbers until the user enters exit to quit.

Solution :
  
def opposite(number):
    return -number
while True:
    user_input = input("Enter a number (or type 'exit' to quit): ")

    if user_input.lower() == "exit":
        print("Exiting the program. Goodbye!")
        break
    try:
        num = float(user_input)
        # Convert to int if there's no decimal part for cleaner output
        if num.is_integer():
            num = int(num)
        print(f"Opposite of {num} is: {opposite(num)}\n")
    except ValueError:
        print("Invalid input! Please enter a valid number or 'exit'.\n")
