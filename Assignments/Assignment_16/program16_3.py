def Add(No1, No2):
    return No1 + No2

def main():
    Number1 = int(input("Enter first Number : "))
    Number2 = int(input("Enter second Number : "))
    Ret = 0

    Ret = Add(Number1, Number2)
    print("Addition is : ", Ret)

if __name__ == "__main__":
    main()