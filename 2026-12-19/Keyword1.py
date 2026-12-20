def Display(Name, Marks, Age):    #every function is by default 'generic'
    print("Student's name:",Name)
    print("Student's marks: ",Marks)
    print("Student's age: ",Age)


def main():
    Display(Age=34,Name="Rani",Marks=78.90)
#   Display(Name="Pooja",Age=36,90.4)  not allowed
   

if __name__=="__main__":
    main()