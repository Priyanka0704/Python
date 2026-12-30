def Cube(No):
    return No**3

def main():
    Number = int(input("Enter a Number : "))
    Ret = Cube(Number)
    print(Ret)

if __name__ == "__main__":
    main()