#positional argument

def Display(Name, Marks, Age):
    print("Student's name:",Name)
    print("Student's marks: ",Marks)
    print("Student's age: ",Age)


def main():
    Display("Madhura",78.90,34)
    Display("Vedika",90.89,32)    #call by positional argument

if __name__=="__main__":
    main()