Addition = lambda no1,no2: no1 + no2

def main():
    No1 = int(input("Enter first Number : "))
    No2 = int(input("Enter second Number : "))

    Ret = Addition(No1, No2)
    print("Addition is : ", Ret)

if __name__ == "__main__":
    main()