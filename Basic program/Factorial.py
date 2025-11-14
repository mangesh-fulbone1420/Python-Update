num =int(input("Enter the Number :"))

factorial = 1

for i in range(1, num + 1):
    factorial *=  i

print(f"The factorial of {num} is {factorial}")

print(type(factorial))