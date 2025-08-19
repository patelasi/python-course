#Appending to a file
with open("file/example.txt", "a+") as file :
    file.write("\nThis line is added later")
    file.seek(0)
    print(file.read())