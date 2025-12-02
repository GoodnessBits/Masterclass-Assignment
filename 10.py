a = [1,2,3,4]
b =["x","y","z"]

for ppt in zip(a,b):
    print(ppt)

# zip reads index by index of the lists i.e 0-0 1-1 2-2 since b does not have a 3rd index it stops, this is why 4 from a is not printed