# Create new directory
import  os
new_dir = r"D:\Lab\Python\python course\new_folder\test.txt"

try:
    os.mkdir(new_dir)
    print(f"Directory {new_dir} created successfully")
except FileExistsError:
    print(f"Directory {new_dir} already exists")
finally:
    print("job done")