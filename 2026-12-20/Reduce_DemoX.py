from functools import reduce

CheckEven =lambda No:(No%2==0)


Increment =lambda no:no+1


Addition =lambda a,b:a+b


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