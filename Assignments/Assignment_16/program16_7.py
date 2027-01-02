def Divisible(No):
    if(No % 5 == 0):
        return True
    else:
        return False


def main():
    Number = int(input("Enter a Number : "))
    Ret = Divisible(Number)
    print(Ret)

if __name__ == "__main__":
    main()