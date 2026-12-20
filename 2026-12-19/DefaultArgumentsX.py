def Area(Radius,pi=3.14):   #default pi value
    Result = None
    Result = pi*Radius*Radius
    return Result

def main():
    Ans= Area(10.5)       #pi is considered default value 3.14
    print(Ans)

    Ans=Area(10.5,7.5)        #pi is considered 7.5 - we give explicitly parameter
    print(Ans)

    Ans=Area(pi=7.5,Radius=10.5)    #both are keyword    
    print(Ans)

if __name__=="__main__":
    main()