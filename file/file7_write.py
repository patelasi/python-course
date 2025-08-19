
f = open("drinks.dat", "w")

while(True):
    v = input("Enter drink name: ")
    if v=="":
        break
    
    f.write(v + "\n")
f.close()