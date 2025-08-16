

def calculator():
    num1 = input("Enter your first number: ")
    num2 = input("Enter your second number: ")
    userinput = input("Enter an operator (+, -, *, /): ")
    if ("num1 and num2 are integer"):
        num1 = int(num1)
        num2 = int(num2)
        #multiplication of numbers entered
        if (userinput == "*"):
            print("this product of number is " + str(mul(num1, num2)))
        #division of numbers entered
        elif(userinput == "/"):
            print("the division of number is equal " + str(div(num1, num2)))
            if num2 == 0:
                return "can not divide by zero"
        #addition of numbers entered
        elif(userinput == "+"):
            print("the addition of number is equal " + str(add(num1, num2)))
        #substraction of numbers entered
        elif(userinput == "-"):
            print("the substraction of numbers is equal " + str(sub(num1, num2)))
        else:
            print("Invalid input")
    else:
        print("Both inputs must be integers.\nTaking you back to the calculator...")
        calculator()

def add(num1, num2):
    return (num1 + num2)
def mul(num1, num2):
    return (num1 * num2)
def sub(num1, num2):
    return (num1 - num2)
def div(num1, num2):
    return (num1 / num2)

if __name__ == "__main__":
    calculator()