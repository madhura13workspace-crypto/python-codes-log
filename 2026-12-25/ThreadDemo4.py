#three threads main, tl,t2
#main is parent, t1 and t2 are children
#ident number is same
import threading

def Demo():
    print("Inside Demo:",threading.get_ident())  #ident stands for identity of thread


def Hello():
    print("Inside Hello:",threading.get_ident())  #ident stands for identity of thread



def main():
    print("Inside main:",threading.get_ident())  #ident stands for identity of thread

    t1 = threading.Thread(target=Demo)           #thread calling Demo
    t2 = threading.Thread(target=Hello)           #thread calling Hello
                        #demo and thread - we are doing callback function
    t1.start()
    t2.start()
    

if __name__=="__main__":
    main()