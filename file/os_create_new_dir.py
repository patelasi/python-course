import os

dir_name = 'test_folder'

if not os.path.exists(dir_name):
    os.mkdir(dir_name)
    print(f"Directory '{dir_name}' created")
else:
    print(f"Directory '{dir_name}' already exists")