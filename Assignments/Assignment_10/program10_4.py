def EvenNumbers(No):
    i = 0

    for i  in range(1, No+1, 1):
        if(i % 2 == 0):
            print(i)

def main():
    Number = int(input("Enter a Number : "))
    Ret = 0

    EvenNumbers(Number)

if __name__ == "__main__":
    main()