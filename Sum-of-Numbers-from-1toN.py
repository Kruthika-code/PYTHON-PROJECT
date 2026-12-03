Problem statement:
Write a Python program that asks the user to enter a positive whole number N and calculates the sum of all whole numbers from 1 up to N (including N), then prints the total.
def sum_to_n(a):
    if a<= 0:
      return "wrong number"
    total=0
    for i in range (1,a+1):
        total=total+i
    return total
number = int(input("Enter a positive whole number: "))
result = sum_to_n(number)
print(result)
