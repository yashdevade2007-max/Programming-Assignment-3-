def cube(no):
    result = 0
    result = no * no * no
    return result

def main():
    Value = int(input("enter the number"))

    ans = cube(Value)
    print(ans)


if __name__ == "__main__":
    main()