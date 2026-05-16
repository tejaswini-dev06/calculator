while True:
    number1 = int(input("enter your number: "))
    number2 = int(input("enter your number: "))
    operation = input("+ or - or * or /: ")
    if operation=="+":
        sum = number1+number2
        print(sum)
    elif operation=="-":
        subtraction = number1-number2
        print(subtraction)
    elif operation=="*":
        multiplication = number1*number2
        print(multiplication)
    else:
        if number2==0:
            print("cannot divide by zero")
        else:
            division = number1/number2
            print(division)

    again = input("calculate again? yes/no: ")
    if again == "no":
        break