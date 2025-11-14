#Make Calculator

def add(x, y):
    return x + y  # Addition
           
def subtract(x, y):
    return x - y  # Subtraction
def multiply(x, y):
    return x * y  # Multiplication
def divide(x, y):
    return x / y  # Division
def power(x, y):
    return x ** y  # Power  
def square(x):
    return x ** 2  # Square
def cube(x):
    return x ** 3  # Cube
def squareroot(x):
    return x ** 0.5  # Square root

print("Please select operation -\n" \
        "1. Add\n" \
        "2. Subtract\n" \
        "3. Multiply\n" \
        "4. Divide\n"\
        "5. Power\n"\
        "6. Square\n"\
        "7. Cube\n"\
        "8. Square root\n"
        )


# Take input from the user
select = int(input("Select operations form 1, 2, 3, 4 ,5 ,6 ,7 ,8 :"))

number_1 = int(input("Enter first number: "))
number_2 = int(input("Enter second number: "))

if select == 1:
    print(number_1, "+", number_2, "=",
                    add(number_1, number_2))

elif select == 2:
    print(number_1, "-", number_2, "=",
                    subtract(number_1, number_2))

elif select == 3:
    print(number_1, "*", number_2, "=",
                    multiply(number_1, number_2))

elif select == 4:
    print(number_1, "/", number_2, "=",
                    divide(number_1, number_2))
elif select == 5:
    print(number_1, "^", number_2, "=",
                    power(number_1, number_2))
elif select == 6:
    print(number_1, "^2", "=",
                    square(number_1))
elif select == 7:
    print(number_1, "^3", "=",
                    cube(number_1))
elif select == 8:
    print(number_1, "^0.5", "=",
                    squareroot(number_1))
else:
    print("Invalid input")