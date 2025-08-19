import os

path = 'funct1.py'

if os.path.exists(path):
    print(f"{path} exists")
else:
    print(f"{path} does not exists")