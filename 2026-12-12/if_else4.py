#if else if ladder

age=int(input("enter age: "))

if((age>=0) and (age<=10)):  #brackets increase readability
    print("ticket price is free")
elif((age>=11) and (age<=40)):
    print("ticket price is 1000rs")
elif((age>=41)and(age<=65)):
    print("ticket prince is 700rs")
else:
    print("ticket price is 500rs")    