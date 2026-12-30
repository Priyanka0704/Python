def BinaryEquivalent(No):
    remainder = 0
    binary = ""

    if No == 0:
        print("Binary Equivalent : 0")
    else:
        while No > 0:
            remainder = No % 2
            binary = str(remainder) + binary
            No = No // 2
        print("Binary equivalent:", binary)
        


def main():
    Number = int(input("Enter a Number : "))
    
    BinaryEquivalent(Number)


if __name__ == "__main__":
    main()


