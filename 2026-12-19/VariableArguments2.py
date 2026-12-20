def Display(*No):  #variable no of arguments
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(10,20.4,"pune",True)  #tuple is heterogeneous

if __name__=="__main__":
    main()