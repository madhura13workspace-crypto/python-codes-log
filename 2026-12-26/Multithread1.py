#serial processing
def Sum(a,b):
    ans=a+b
    print("Addition is: ",ans)


def Sub(a,b):
    ans=a-b
    print("Substraction is: ",ans)


def main():
    print("Main thread started")
    Sum(10,11)
    Sub(10,11)
    print("Main thread terminated")


if __name__=="__main__":
    main()