x = int(input("Enter th input value : "))

match x%2==0:
    case True:
        print(f"You entered the even number : {x}")
    case _:
        print(f"You entered the odd number : {x}")


