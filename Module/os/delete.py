import os
import stat

file = r"D:\Lab\Python\python course\new_folder\temp.txt"


try:
    os.chmod(file,stat.S_IWRITE)
    os.remove(file)
    print(f"file {file} removed")
except FileNotFoundError:
    print(f" file {file} not found")
except PermissionError:
    print("Permission error")
except Exception as e:
    print(f"unexpected error: {e}")