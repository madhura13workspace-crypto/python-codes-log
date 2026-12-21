def Summation(values):
    print("values from Summation function: ",values)
    print(len(values))


def main():
    data=[]

    size=int(input("enter number of elements : "))

    print("plz enter the elements:")
    for i in range(size):
        No=int(input())
        data.append(No)

    Summation(data)


if __name__=="__main__":
    main()