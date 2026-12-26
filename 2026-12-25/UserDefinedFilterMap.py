def CheckEven(No):
    return (No%2==0)
        

def Increment(No):
    return No+1

def FilterX(Task,Elements):
    result=[]
    for no in Elements:
        ret=Task(no)
        if (ret==True):
            result.append(no)

    return result

def MapX(Task,Elements):
    result=[]
    for no in Elements:
        ret=Task(no)
        
        result.append(ret)

    return result



def main():
    data=[1,2,3,4,5,6]

    print("input data: ",data)

    Fdata=list(FilterX(CheckEven,data))
    print("data after filter: ",Fdata)

    Mdata=list(MapX(Increment,Fdata))
    print("data after map: ",Mdata)

if __name__=="__main__":
    main()