from functools import reduce

Maximum = lambda a,b : a if a > b else b   

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print(Data)

    Max = reduce(Maximum, Data)

    print("Maximum element is : ",Max)

if __name__ == "__main__":
    main()