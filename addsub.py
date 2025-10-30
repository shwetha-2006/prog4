num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
add = num1 + num2
sub = num1 - num2
multiplication = num1 * num2
if num2 != 0:
    division = num1 / num2
else:
    division = "undefined (cannot divide by zero)"

print("The sum of the numbers is:", add)
print("The difference of the numbers is:", sub)
print( "The multiplication of the numbers is:",multiplication)
print( "The division of the numbers is:",division)
