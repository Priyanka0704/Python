def ReversedNumber(No):
    Sum = 0 
    RevNumber = 0

    while No != 0:
        Digit = No % 10

        RevNumber = RevNumber * 10 + Digit

        No = No // 10        

    return RevNumber


def main():
    Number = int(input("Enter Number : "))
    
    Ret = ReversedNumber(Number)
    print("Reversed Number is : ", Ret)

if __name__ == "__main__":
    main()