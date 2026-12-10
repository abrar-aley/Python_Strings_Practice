import os

os.chdir("D:\\Learnings\\SANDBOX")

def read_file(path):
    if os.path.exists(path):
        with open(path,"r") as f:
            content= f.read()
            return content
    else:
        print("File not found!")

print(read_file("D:\\Learnings\\SANDBOX\\notes.txt"))

print(read_file("D:\\Learnings\\SANDBOX\\abc.txt"))
