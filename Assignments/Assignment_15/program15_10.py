EvenNumbers = lambda No : No % 2 == 0

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    EvenList = list(filter(EvenNumbers, Data))
    EvenCount = len(EvenList)

    print("Count of Even Numbers : ", EvenCount)

if __name__ == "__main__":
    main()