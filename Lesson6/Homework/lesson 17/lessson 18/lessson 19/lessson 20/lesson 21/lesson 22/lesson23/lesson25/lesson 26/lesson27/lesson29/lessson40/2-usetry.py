print("Give me tow numbers to divide them ")
print("Enter 'q' to exit the app")
while True:
    firstnumber =input("\nEnter first number: ")
    if firstnumber == "q":
        break
    secondnumber = input("\nEnter second number: ")
    if secondnumber == "q":
        break
    
    try:
        answer = int(firstnumber) / int(secondnumber)
    except ZeroDivisionError:
        print("you can not divide number by zero ")
    else:
        print(answer)