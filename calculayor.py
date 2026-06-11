def addition():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1+num2
    print(total)
def subtraction():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1-num2
    print(total)
def multiplication():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1*num2
    print(total)
def division():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1/num2
    print(total)
def modulus():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1%num2
    print(total)
def floor_division():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1//num2
    print(total)
def power():
    num1,num2=input("Enter numbers separated by space : ").split()
    num1=int(num1)
    num2=int(num2)
    total=num1**num2
    print(total)
choice=0
while choice!=8:
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Modulus")
    print("6.Floor Division")
    print("7.Power(Exponentiation)")
    print("8.Exit")
    choice=int(input("Enter your choice : "))
    if choice==1:
        addition()
    elif choice==2:
        subtraction()
    elif choice==3:
        multiplication()
    elif choice==4:
        division()
    elif choice==5:
        modulus()
    elif choice==6:
        floor_division()
    elif choice==7:
        power()
print("Thank You!")