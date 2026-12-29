def DigitSum(No):
    Sum = 0 

    while No != 0:
        Digit = No % 10
        No = No // 10
        

        Sum = Sum + Digit

    return Sum


def main():
    Number = int(input("Enter Number : "))
    
    Ret = DigitSum(Number)
    print("Sum of Digit is : ", Ret)

if __name__ == "__main__":
    main()