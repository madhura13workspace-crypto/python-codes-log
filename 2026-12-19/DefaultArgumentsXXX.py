def Area(Radius=10.5,pi=3.14):   
    Result = None
    Result = pi*Radius*Radius
    return Result

def main():
    Ans= Area()       
    print(Ans)

    Ans=Area(20.5)       
    print(Ans)

    Ans=Area(20.5,7.5)    
    print(Ans)

if __name__=="__main__":
    main()