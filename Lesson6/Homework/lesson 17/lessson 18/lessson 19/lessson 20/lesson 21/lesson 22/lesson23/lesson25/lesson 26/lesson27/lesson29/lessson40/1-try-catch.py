#errror handler => try-catch

try:
    print(5/0)
except ZeroDivisionError:
    print("you can not divide number by zero")