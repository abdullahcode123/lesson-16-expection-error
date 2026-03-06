try:
    valid=False
    while not valid:
        n=int(input("Enter any number : "))
        while n%2 ==0:
            print("Bye")
        print(n,"the number is odd")
        valid=True
except ValueError as ex:
    print("The value is wrong")