#list all files and directory in a path
import os

path = "D:\Lab\Python\python course"

print(f"Listing files abd directorys in  {path}")

for entry in os.listdir(path):
    print(entry)