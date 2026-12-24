def Divisible(A):
    if ((A % 3 == 0) and (A % 5 == 0)):
        print("divisible by 3 and 5")
    else:
        print("not divisible by 3 and 5")

def main():
    A = int(input("enter the number"))

    Divisible(A)

if __name__ == "__main__":
    main()