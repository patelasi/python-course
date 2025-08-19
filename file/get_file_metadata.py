import os
import time

def file_info(filename):
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        modified_time = time.ctime(os.path.getmtime(filename))
        print(f"Size: {size} bytes")
        print(f"Last modified time: {modified_time}")
    else:
        print("file does not exists")

file_info("file/example.txt")