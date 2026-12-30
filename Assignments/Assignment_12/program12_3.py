def Addition(no1, no2):
    return no1 + no2

def Substraction(no1, no2):
    return no1 - no2

def Multiplication(no1, no2):
    return no1*no2

def Division(no1, no2):
    return no1//no2

#main function
def main():
    No1 = int(input("Enter First Number : "))
    No2 = int(input("Enter Second Number : "))
    Ret = 0

    Ret = Addition(No1,No2)
    print("Addition is : ", Ret)
    
    Ret = Substraction(No1,No2)
    print("Substraction is : ", Ret)

    Ret = Multiplication(No1,No2)
    print("Multiplication is : ", Ret)


    Ret = Division(No1,No2)
    print("Division is : ", Ret)

if __name__ == "__main__":
    main()