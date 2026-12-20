def Area(Radius,pi):
    Result = Noneresult = pi*Radius*Radius
    return Result

def main():
    Ans=Area(10.5,3.14)
    print(Ans)

    Ans=Area(pi=3.14,Radius=10.5)
    print(Ans)

if __name__=="__main__":
    main()