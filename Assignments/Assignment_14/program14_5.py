isEven = lambda No : True if No % 2 == 0 else False

def main():
    Number = int(input("Enter a Number : "))

    print(isEven(Number))

if __name__ == "__main__":
    main()