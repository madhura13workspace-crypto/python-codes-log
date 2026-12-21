from functools import reduce

def CheckEven(No):
    return (No%2==0)


def Increment(no):
    return no+1


def Addition(a,b):
    return a+b


def main():
    data=[1,2,3,4,5,6]
    print("input data: ",data)

    Fdata=list(filter(CheckEven,data))
    print("data after filter: ",Fdata)

    Mdata=list(map(Increment,Fdata))
    print("data after mapping: ",Mdata)

    Rdata=reduce(Addition,Mdata)
    print("data after reduce: ",Rdata)


if __name__=="__main__":
    main()