#positional argument, issues

def Display(Name, Marks, Age):    #every function is by default 'generic'
    print("Student's name:",Name)
    print("Student's marks: ",Marks)
    print("Student's age: ",Age)


def main():
    Display(34,"Rani",78.90)  #calling by positional argument is risky

   

if __name__=="__main__":
    main()