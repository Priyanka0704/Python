from functools import reduce

Minimum = lambda a,b : a if a < b else b   

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print(Data)

    Min = reduce(Minimum, Data)

    print("Minimum element is : ",Min)

if __name__ == "__main__":
    main()