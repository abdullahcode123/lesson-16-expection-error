#value error 
try:
    num=int(input("Enter any number:"))
    print("The given number is",num)
except ValueError as ex:
    print("An error accours",ex)