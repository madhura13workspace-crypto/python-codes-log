#two threads main and tl
#main is parent, t1 is child
#ident number is same
import threading

def Demo():
    print("Inside Demo:",threading.get_ident())  #ident stands for identity of thread


def main():
    print("Inside main:",threading.get_ident())  #ident stands for identity of thread

    t1 = threading.Thread(target=Demo)           #thread calling Demo
    t1.start()
    

if __name__=="__main__":
    main()