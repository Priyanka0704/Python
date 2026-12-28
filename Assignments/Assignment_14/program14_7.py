Check = lambda No : True if No % 5 == 0 else False

def main():
    Number = int(input("Enter a Number : "))
    print(Check(Number))


if __name__ == "__main__":
    main()