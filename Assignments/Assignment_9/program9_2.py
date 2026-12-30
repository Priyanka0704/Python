def ChkGreater(No1, No2):
    if(No1 > No2):
        return No1
    else:
        return No2

def main():
    Number1 = int(input("Enter first Number : "))
    Number2 = int(input("Enter second Number : "))

    Ret = ChkGreater(Number1, Number2)
    print(Ret, "is greater")


if __name__ == "__main__":
    main()