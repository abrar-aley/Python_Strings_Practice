import os

os.chdir("D:\\Learnings\\SANDBOX")

#with open("hello.txt","a") as f:
 #   f.write("\ni like reading books\ni am a stoic person by nature\n")

with open("hello.txt","r") as fr:
    print("read() Function ------------------------")
    content=fr.read()
    print(content)       #printing whole content at once
with open("hello.txt","r") as fr:
    print("readlines() Function ------------------------")
    content1=fr.readlines()# read lines one by one at once
    print(content1)
with open("hello.txt","r") as fr:
    print("readline() Function ------------------------")
    print(fr.readline())
    print(fr.readline())   #read one line at a time
with open("hello.txt","r") as fr:
    print("for loop Function ------------------------")
    for line in fr:
        print(line,end="")



