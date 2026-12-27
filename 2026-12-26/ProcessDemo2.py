import os
#there is getident not pident, parent's id isn't given directly for security issues

def Demo():
    print("PID is: ",os.getpid())

print("PID is: ",os.getpid())  
Demo()