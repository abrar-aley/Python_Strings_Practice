import os

os.chdir("D:\\Learnings\\SANDBOX")

with open("notes.txt","r") as f:
    f.read(10)
    print(f.tell())
    f.seek(0)
    print(f.tell())
    f.read(5)
    print(f.tell())
