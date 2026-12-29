from functools import reduce

Addition = lambda a,b : a+b 

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print(Data)

    Sum = reduce(Addition, Data)

    print("Addition of all elements : ",Sum)

if __name__ == "__main__":
    main()