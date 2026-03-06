try:
    num1,num2=eval(input("enter any number two number seprated by comma 2,0:"))
    res=num1/num2
    print("the answer is :",res)
except SyntaxError as ex:
    print("Number must seprated by comma")
except ZeroDivisionError as ex:
    print("It's a zero division error: ",ex)
except:
    print("An error accoured")
else:
    print("no error")
finally:
    print("Whatever i will accour")