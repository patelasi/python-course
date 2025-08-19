import os
import shutil

source_dir = r"D:\Lab\Python\python course\new_folder"
target_dir = r"D:\Lab\Python\python course\new_folder_2"

for dirpath, dirnames, filenames in os.walk(source_dir):
    print(filenames)
    print(dirpath)
    print(dirnames)
    for filename in filenames:
        if filename.lower().endswith('.txt'):
            source_file = os.path.join(dirpath, filename)
            print(f"source_file: {source_file}")
            
            # rel_path = os.path.relpath(dirpath, source_dir)
            # print(f"rel_path : {rel_path}")
            
            # target_folder = os.path.join(target_dir,rel_path)
            # print(f"target_folder: {target_folder}")
            
            # os.makedirs(target_folder, exist_ok=True)
            
            target_file = os.path.join(target_dir, filename)
            try:
                shutil.copy2(source_file, target_file)
                
                print(f" Copied: {source_file} -- > {target_file}")     
            except PermissionError:
                print(f"Skipped (in use): {source_file}")
                       
            
        