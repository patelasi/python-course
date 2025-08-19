# Reading line by line

with open("file/example.txt", "r") as file:
    for line in file:
        print(line.strip())