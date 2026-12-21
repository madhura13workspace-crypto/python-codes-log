CheckEven=lambda No: (No%2 ==0)   #CheckEven is temporary name to call this lambda function

result=CheckEven(11)
if(result == True):
    print("it is even number")
else:
    print("it is odd number")
