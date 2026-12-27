#checking time of microprocessor
import time
import threading
def SumEven(No):
    Sum=0
    print("even thread started")
    for i in range(2,No,2):
        Sum=Sum+i
    print("sum of even elements: ",Sum)  


def SumOdd(No):
    Sum=0
    print("odd thread started")
    for i in range(1,No,2):
        Sum=Sum+i
    print("sum of odd elemnets: ",Sum)      


def main():
    print("Main thread started")
    start_time=time.perf_counter()

    t1 = threading.Thread(target=SumEven, args=(900000,))
    t2 = threading.Thread(target=SumOdd, args=(900000,))
    t1.start()
    t2.start()
    

    end_time=time.perf_counter()
    print(f"time required:{end_time-start_time:4f}")    
    
    print("Main thread terminated")

    
if __name__=="__main__":
    main()