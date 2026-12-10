import os

os.chdir("D:\\Learnings\\SANDBOX")

word= input("Enter a word: ")

with open("notes.txt", "r") as f:
    content= f.read()
lines= content.splitlines()
for index,line in enumerate(lines):
    words= line.split()
    if word in words:
        print(line,index+1)