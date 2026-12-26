def CheckEven(No):
    return (No%2==0)


def Increment(No):
    return No+1

def Addition(A,B):
    return A+B

def FilterX(Task,Elements):
    result=[]
    for no in Elements:
        ret=Task(no)
        if (ret==True):
            result.append()

    return result

def MapX(Task,Elements):
    result=[]
    for no in Elements:
        ret=Task(no)
        
        result.append(ret)

    return result

#[3,5,7,9]
def reduceX(Task,Elements):
    ret=0
    for no in Elements:
        ret=Task(ret,no)
    return ret

    


def main():
    data=[1,2,3,4,5,6,7,8,9]

    print("input data: ",data)

    Fdata=list(FilterX(CheckEven,data))
    print("data after filter: ",Fdata)  #2,4,6,8

    Mdata=list(MapX(Increment,Fdata))
    print("data after map: ",Mdata)     #3,5,7,9

    Rdata=reduceX(Addition,Mdata)
    print("data after Rdata: ",Rdata)

if __name__=="__main__":
    main()