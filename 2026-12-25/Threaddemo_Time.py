#checking time of microprocessor
import time
def SumEven(No):
    Sum=0
    for i in range(2,No,2):
        Sum=Sum+i
    print("sum of even elements: ",Sum)  


def SumOdd(No):
    Sum=0
    for i in range(1,No,2):
        Sum=Sum+i
    print("sum of even elemnets: ",Sum)      


def main():
    start_time=time.perf_counter()

    SumEven(900000)
    SumOdd(900000)

    end_time=time.perf_counter()

    print(f"time required:{end_time-start_time:4f}")    #f means formatted, 4 means 4 digits after decimal

if __name__=="__main__":
    main()