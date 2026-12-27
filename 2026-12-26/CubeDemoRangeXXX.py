import time
import os
def SumCube(No):
    sum=0
    print("PID is: ",os.getpid())
    for i in range(1, No+1):
        sum=sum+(i**3)
    return sum

def main():
    start_time=time.perf_counter()

    data=[10000000,20000000,30000000,40000000]
    result=[]

    for no in data:
        ret=SumCube(no)
        result.append(ret)
    print(result)

    end_time=time.perf_counter()

    print(f"time required:{end_time-start_time:.4f}")



if __name__=="__main__":
    main()

