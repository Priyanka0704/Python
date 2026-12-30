def RectArea(Length, Width):
    return Length * Width

def main():
    length = int(input("Enter length : "))
    width = int(input("Enter Width : "))
    Ret = 0

    Ret = RectArea(length,width);

    print("Area of Rectangle : ", Ret)    

if __name__ == "__main__":
    main()