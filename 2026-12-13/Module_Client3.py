from Arithmetic import Addition, Substraction

def main():
    value1=int(input("enter first num:"))
    value2=int(input("enter second num:"))

    ans=Addition(value1,value2) 
    print("addition is: ",ans)

    ans=Substraction(value1,value2) 
    print("Diffrence is: ",ans)


if __name__=="__main__" :  #execution starts : starter
    main()