Divisible = lambda No : No % 3 == 0 and No % 5 == 0 

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    FData = list(filter(Divisible, Data))

    print("List of Numbers divisible by 3 and 5 : ", FData)

if __name__ == "__main__":
    main()