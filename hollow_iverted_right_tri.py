row = int(input("enter the size of row: "))

for i in range(row, 0, -1):
    for j in range (1, i+1):
        if j == 1 or j == i or i == row:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()