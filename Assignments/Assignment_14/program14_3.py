Maximum = lambda no1,no2: no1 if no1 > no2 else no2

def main():
    No1 = int(input("Enter first Number : "))
    No2 = int(input("Enter second Number : "))

    Ret = Maximum(No1, No2)
    print("Maximum Number is", Ret)

if __name__ == "__main__":
    main()