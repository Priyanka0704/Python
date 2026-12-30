def Sum(No):
    Sum = 0
    i = 0

    for i in range(1, No+1, 1):
        if i > 0:
            Sum = Sum + i
    return Sum


def main():
    Number = int(input("Enter a Number : "))
    Ret = 0

    Ret = Sum(Number)
    print("Sum of First N natural Numbers : ", Ret)

if __name__ == "__main__":
    main()