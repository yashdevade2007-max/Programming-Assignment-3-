def chkgreater(A,B):
    if (A > B):
        print("A is a greater")
    else :
        print("B is a greater")

def main():
    A = int(input("enter the first number"))
    B = int(input("enter the second number"))

    chkgreater(A,B)
    
if __name__ == "__main__":
    main()
