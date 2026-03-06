age=int(input("Enter your age:"))
try:
    if age%2 ==0:
        print("your age is even")
    else:
        print("your age is odd")
except ValueError as e:
    print("There is a value error",e)
