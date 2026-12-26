#same ident number
import threading

def Demo():
    print("Inside Demo:",threading.get_ident())  #ident stands for identity of thread


def main():
    print("Inside main:",threading.get_ident())  #ident stands for identity of thread
    Demo()

if __name__=="__main__":
    main()