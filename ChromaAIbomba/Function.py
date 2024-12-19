import os

def read_files_from_path(path):
    try:
        list_of_files = os.listdir(path)
        return list_of_files
    except FileNotFoundError:
        return False

def catch_txt_files(path):
   files = read_files_from_path(path)
   txt_files = {}
   if files == False:
       return False
   else:
       for file in files:
           if file.endswith(".txt"):
               with open(f"{path}/{file}", "r") as f:
                   splitted = split_file(f.read())
                   for i in range(len(splitted)):
                        filename = file.removesuffix(".txt") + f"{i}.txt"
                        txt_files[filename] = splitted[i]

       return txt_files

def split_file(file, size=1000):
    splitted_file = []
    for i in range(0, len(file), size):
        splitted_file.append(file[i:i+size])
    return splitted_file

# print(catch_txt_files("./data"))



