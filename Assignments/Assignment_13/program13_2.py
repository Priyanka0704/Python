def CircleArea(Radius, PI):
    return PI * Radius * Radius

def main():
    radius = int(input("Enter radius : "))
    Ret = 0
    PI = 3.14

    Ret = CircleArea(radius, PI);

    print("Area of Rectangle : ", Ret)    

if __name__ == "__main__":
    main()