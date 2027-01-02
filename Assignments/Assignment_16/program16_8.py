def Display(No):
    i = 0
    
    for i in range(5):
        print("*", end = " ")



def main():
    Number = int(input("Enter a Number : "))
    Display(Number)

if __name__ == "__main__":
    main()