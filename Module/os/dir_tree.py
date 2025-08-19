import os
root_dir= r"D:\Lab\Python\python course\Module\os"
print(os.walk(root_dir))
for dirpath,dirnames,filename in os.walk(root_dir):
    print(f"Directory: {dirpath}")
    print(f"dirnames {dirnames}")
    # print(f"dirnames {dirnames}")
    for file in filename:
        print(f"filename: {file}")