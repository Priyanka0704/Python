isOdd = lambda No : True if No % 2 == 1 else False

def main():
    Number = int(input("Enter a Number : "))

    print(isOdd(Number))

if __name__ == "__main__":
    main()