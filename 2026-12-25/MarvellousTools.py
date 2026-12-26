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

#[3,5,7,9]
def reduceX(Task,Elements):
    ret=0
    for no in Elements:
        ret=Task(ret,no)
    return ret
