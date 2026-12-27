
import multiprocessing
import os

def SumEven():
    print("even process started with pid: ",os.getpid())
    print("PID of Parent of even is: ",os.getppid())
    
def SumOdd():
    print("odd process started with pid: ",os.getpid())
    print("PID of Parent of odd is: ",os.getppid())
          


def main():
    print("Main process started with PId: ",os.getpid())
    print("PID of parent process of main process: ",os.getppid())
    t1 = multiprocessing.Process(target=SumEven)
    t2 = multiprocessing.Process(target=SumOdd)
    t1.start()
    t2.start()

    t1.join()
    t2.join()  
    
    print("Main process terminated")

    
if __name__=="__main__":
    main()