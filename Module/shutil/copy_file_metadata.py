import shutil

src = r"D:\Lab\Python\python course\Module\shutil\source.txt"
dst = r"D:\Lab\Python\python course\Module\shutil\dest2.txt"

shutil.copy2(src, dst)

print(f"file copied : {dst}")