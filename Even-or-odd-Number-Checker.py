Problem Statement:
Write a Python program that asks the user to enter a whole number (int) and checks whether that number is even or odd, then prints a clear message showing the result.
a=int(input("ENTER A WHOLE NUMBER:"))
if a<0:
  print("wrong number")
if a%2 == 0:
    print(a," is a even number")
else:
    print(a," is a odd number")

 0r
def check_number(a):
    if a < 0:
        return "Wrong number"
    elif a % 2 == 0:
        return "Even number"
    else:
        return "Odd number"


numabcd = int(input("ENTER A WHOLE NUMBER: "))
result = check_number(numabcd)
print(result)
