def DigitCount(No):
    Count = 0 

    while No != 0:
        No = No // 10

        Count = Count + 1

    return Count


def main():
    Number = int(input("Enter Number : "))
    
    Ret = DigitCount(Number)
    print("Count of Digit is : ", Ret)

if __name__ == "__main__":
    main()