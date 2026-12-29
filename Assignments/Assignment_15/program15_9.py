from functools import reduce

Product = lambda a,b : a*b 

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print(Data)

    RData = reduce(Product, Data)

    print("Product of all elements : ",RData)

if __name__ == "__main__":
    main()