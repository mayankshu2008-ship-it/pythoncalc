# python calculator with if else statements 
a = float(input("Enter a number: "))
b = float(input("Enter another number: "))
c = input('Enter an operator (+, -, *, /):')
if c == '+':
    print(a + b)
    print('The sum of two numbers is:', a+b)
elif c == '-':
    print(a - b)
    print('The difference of two numbers is:', a-b)
elif c == '*':
    print(a * b)
    print('The product of two numbers is:', a*b)
elif c == '/':
    if b == 0:
        print('Dont play with me')
    else:
        print(a/b)
        print('The quotient of two numbers is:', a/b)
