def Summation(values):
    sum=0
    for x in values:
        sum=sum+x
    
    return sum 

def main():
    data=[]

    size=int(input("enter number of elements : "))

    print("plz enter the elements:")
    for i in range(size):
        No=int(input())
        data.append(No)

    ans=Summation(data)
    print("summation is: ",ans)
    


if __name__=="__main__":
    main()