Largest = lambda no1,no2,no3: no1 if (no1 > no2 and no1 > no3) else (no2 if no2 > no3 else no3) 

def main():
    No1 = int(input("Enter first Number : "))
    No2 = int(input("Enter second Number : "))
    No3 = int(input("Enter second Number : "))


    Ret = Largest(No1, No2, No3)
    print("Largest Number is", Ret)

if __name__ == "__main__":
    main()