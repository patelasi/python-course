import os

old_dir = r"D:\Lab\Python\python course\test_folder"
new_dir = r"D:\Lab\Python\python course\new_folder"

try:
    os.rename(old_dir, new_dir)
    print(f"renamed {new_dir} successfully")
except FileExistsError:
    print(f"already {new_dir} exists")
except FileNotFoundError:
    print(f"file {old_dir} not found")