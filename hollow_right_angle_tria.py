row = int (input("enter the size of row: "))

for i in range (1,row + 1):
    for j in range (1,i+1):
        if j == 1 or i == row or i == j:
            print ("*", end= " ")
        else:
            print(" ", end= " ")
    print()