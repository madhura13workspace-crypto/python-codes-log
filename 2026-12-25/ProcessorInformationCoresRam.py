import psutil
import platform 

print("processor: ",platform.processor())
print("architechture: ",platform.machine())

print("physical cores: ",psutil.cpu_count(logical=False))
print("logical cores: ",psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
print("Total RAM: ",RAM.total / (1024**3)," GB")

HDD = psutil.disk_usage("/")
print("Total disk size: ",HDD.total /(1024**3)," GB")
print("Used disk size: ",HDD.used /(1024**3)," GB")
print("Free disk size: ",HDD.free /(1024**3)," GB")