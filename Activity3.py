try:
    num1,num2=eval(input("Enter two number,seprated by a comma : "))
    result=num1/num2
    print("result is",result)
except ZeroDivisionError:
    print("Division by zero is error !!")
except SyntaxError:
    print("comma is missing.Enter number seperated by comma like this 1,2")
except:
    print("wrong input")
else:
    print("wrong exception")
finally:
    print("This will execute no matter what")