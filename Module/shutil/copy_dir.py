import shutil

src = r"D:\Lab\Python\python course\Module\shutil\test1"
dst = r"D:\Lab\Python\python course\Module\shutil\test3"

shutil.copytree(src, dst)

print("directory copied....")