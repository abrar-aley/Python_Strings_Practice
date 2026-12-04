import os

SANDBOX= "D:\\Learnings\\SANDBOX"
if not os.path.exists(SANDBOX):
    os.mkdir(SANDBOX)
os.chdir(SANDBOX)

with open ("hello.txt","w") as f:
    f.write("Hello guys\nMy name is Abrar Ali\nI am learning python")
with open("hello.txt","r") as f:
    content= f.read()
    print(content)
