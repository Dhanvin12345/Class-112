try:
    num1 , num2 = eval(input("Enter any two numbers"))
    print(num1 / num2)

except ZeroDivisionError:
    print("Division by zero is not possible")

except SyntaxError:
    print("The comma is missing")

except:
    print("Wrong Input")

else:
    print("No exceptions")

finally:
    print("This will excecute no matter what")