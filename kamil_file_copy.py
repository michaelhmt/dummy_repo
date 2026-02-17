
import os
import glob

#Specify the directory path:
path = "C:/Users/kamil-l/Downloads"

# shoudnt change anything on server/only local directory

os.makedirs(path, exist_ok=True)

# Initialize an empty list to store file names:
filelist = []

#Traverse the directory tree
for root, dirs, files in os.walk(path):
    for file in files:
        # Add the full path of the file to the list:
        filelist.append(os.path.join(root, file))

#filter files with py. extension:

filelist = []
for root, dirs, files in os.walk(path):
    for file in files:
        filelist.append(os.path.join(root, file))

#count all files in directory and sub-directories:

    path = "C:/Users/kamil-l/Downloads"
    filelist = []

#initialize file counter:
file_count = 0

# Traverse the directory tree
for root, dirs, files in os.walk(path):
    file_count += len(files)


    for file in files:
        print("File:", file)
        print("File:", os.path.join(root, file))
        fullpath = os.path.join(root, file)
        print("Filesize:", os.path.getsize(fullpath))

def get_file_size_units(filepath):
    size_bytes = os.path.getsize(file_path)
    size_mb = size_bytes / 1024 / 1024
    return size_mb

def get_size(file_path):
    bytes = os.path.getsize(file_path)
    if bytes < 1024:
        return f"{bytes} bytes"
    kb_size = bytes / 1024
    if kb_size < 1024:
        return f"{kb_size:.2f} KB"
    mb_size = kb_size / 1024
    if mb_size < 1024:
        return f"{mb_size:.2f} MB"
    gb_size = mb_size / 1024
    return f"{gb_size:.2f} GB"

print(f'Total number of files: {file_count}')

#use globe module

glob.glob(path + "/*")

print(files)

# Print all file names:
for name in filelist:
    print(name)
