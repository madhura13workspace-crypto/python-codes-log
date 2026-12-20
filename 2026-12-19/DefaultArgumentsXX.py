'''
def Area(pi=3.14,Radius):   #default argument should be at end, error
    Result = None
    Result = pi*Radius*Radius
    return Result

def main():
    Ans= Area(10.5)       
    print(Ans)

    Ans=Area(10.5,7.5)       
    print(Ans)

    Ans=Area(pi=7.5,Radius=10.5)    
    print(Ans)

if __name__=="__main__":
    main()'''