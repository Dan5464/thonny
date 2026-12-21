def safe_calculator():
    print("welcome to the safe calculator app")
    
    while True:
        try:
            num1 = int(input("Enter the first number: "))
        except ValueError:
            print("Please enter a valid number")
            continue
        
        try:
            num2 = int(input("Enter the second number: "))
        except ValueError:
            print("Please enter a valid number")
            continue
        
        symbol = input("Please pick 1 of these symbols(+,-,/,*): ").strip()
        
        
        try:
            if symbol == "+":
                result = num1 + num2
            elif symbol == "-":
                result = num1 - num2
            elif symbol == "/":
                result = num1/num2
            elif symbol == "*":
                result = num1*num2
            else:
                raise ValueError("invalid operator")
        except ZeroDivisionError:
            print("Error cannot divide by 0")
            continue
        except ValueError:
            print("Please enter a valid operator between(+,-,/,*)")
            continue
        
        print("The final result is {}".format(result))
        
        continue_cal = input("Do you want to continue the calculation enter yes or no: ").strip().lower()
        
        if continue_cal == "yes":
            continue
        elif continue_cal == "no":
            print("Thank you for using the calculator. Goodbye!")
            break
        else:
            print("Please enter yes or no")
            continue

safe_calculator()
        
    

        
    