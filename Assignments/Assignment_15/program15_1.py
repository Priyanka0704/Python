Square = lambda No : No**2 

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    SqaureList = list(map(Square, Data))

    print("List of Sqaures of Each number : ",SqaureList)

if __name__ == "__main__":
    main()
