def Summation(values):
    sum=0
    for x in values:
        sum=sum+x
    
    print("summation is: ",sum)  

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