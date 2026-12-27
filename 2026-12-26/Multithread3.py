import threading
def Sum(a,b):
    ans=a+b
    print("Addition is: ",ans)


def Sub(a,b):
    ans=a-b
    print("Substraction is: ",ans)


def main():
    print("Main thread started")

    t1 = threading.Thread(target=Sum, args=(11,10,))
    t2 = threading.Thread(target=Sub, args=(11,10,))

    t1.start()
    t2.start()

    
    print("Main thread terminated")

  


if __name__=="__main__":
    main()