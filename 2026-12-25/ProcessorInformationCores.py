import psutil
import platform 

print("processor: ",platform.processor())

print("architechture: ",platform.machine())

print("physical cores: ",psutil.cpu_count(logical=False))

print("logical cores: ",psutil.cpu_count(logical=True))