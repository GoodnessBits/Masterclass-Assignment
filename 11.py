rows = 2
columns = 3

for i in range(rows):
    for j in range(columns):
        print(f"{i},{j}", end=" ")
    print()

    # by default python adds \n at the end of each print but the end="" tells python what to print instead of \n