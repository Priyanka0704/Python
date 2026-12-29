CheckLength = lambda str : len(str) > 5 

def main():
    Data  = []

    Size = int(input("Enter how many elements you want: "))

    print("Please enter the elements : ")

    for i in range(Size):
        str = input()
        Data.append(str)

    print(Data)

    StringList = list(filter(CheckLength, Data))

    print("List of Even Numbers : ", StringList)

if __name__ == "__main__":
    main()