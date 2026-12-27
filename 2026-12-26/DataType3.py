a=(11)  #acc to py.org , single element inside tuple is mutable , treated as int,or float, hence security issue.
b=(11,)

print(type(a))
print(type(b))