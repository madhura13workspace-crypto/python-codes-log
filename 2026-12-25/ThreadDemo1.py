import threading

def main():
    print("Inside main:",threading.get_ident())  #ident stands for identity of thread

if __name__=="__main__":
    main()