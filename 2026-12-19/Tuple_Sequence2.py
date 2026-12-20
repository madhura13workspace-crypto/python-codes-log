Data = (10,20,30,40)

print(Data)


#tuple is immutable, error isnt here but it's runtime
#compiled time error-while writing also called syntax error , runtime error-while running


Data[0]=11      #error
Data[1]=21      #error

print(Data)

Data.append(50)   #error
print(Data)