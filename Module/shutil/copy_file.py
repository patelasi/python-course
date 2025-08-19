import shutil

src = r"D:\Lab\Python\python course\Module\shutil\source.txt"
dst = r"D:\Lab\Python\python course\Module\shutil\dest.txt"

shutil.copy(src, dst)

print(f"file copied : {dst}")