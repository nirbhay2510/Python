def calculator(choice,num1,num2):
    match choice:
        case 1:
            print(num1+num2)
        case 2:
            print(num1-num2)
        case 3:
            print(num1*num2)
        case 4:
            print(num1/num2)
        case _:
            print("Invalid")


temp=35