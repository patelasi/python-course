import shutil

src = r"D:\Lab\Python\python course\Module\shutil\file_to_move.txt"
dst = r"D:\Lab\Python\python course\Module\shutil\MOvedfile.txt"

shutil.move(src, dst)

print("file renamed")