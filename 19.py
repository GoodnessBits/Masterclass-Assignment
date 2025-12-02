flags = [True, False, True, True, False]

count = 0
# this tells python to initialize a counter 1 is true and 0 is false in python
for flag in flags:
    if flag == True:
# this checks if current item is true
        count += 1
#add 1 to count
print(count)
