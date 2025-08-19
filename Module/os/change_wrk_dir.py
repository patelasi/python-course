import os

new_cwd = r"D:\Lab\Python\python course\new_folder"

cwd = os.getcwd()

os.chdir(new_cwd)
print(f" old dir {cwd} and new current working dir: {new_cwd}")