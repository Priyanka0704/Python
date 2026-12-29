OddNumbers = lambda No : No % 2 == 1 

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    OddList = list(filter(OddNumbers, Data))

    print("List of Odd Numbers : ", OddList)

if __name__ == "__main__":
    main()