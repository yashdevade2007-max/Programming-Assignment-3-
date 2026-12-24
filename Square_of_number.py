def square(no):
    result = 0
    result = no * no
    return result

def main():
    no = int(input("enter the number"))

    ans = square(no)
    print(ans)

if __name__ == "__main__":
    main()
