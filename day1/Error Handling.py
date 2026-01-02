try:
    a=int(input("enter a number:"))
    b=int(input("enter another number:"))
    print(a/b)
except ZeroDivisionError:
    print("Division by zero is not allowed")
except ValueError:
    print("Please enter valid numbers")