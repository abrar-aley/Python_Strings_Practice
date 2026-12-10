import os

os.chdir("D:\\Learnings\\SANDBOX")


with open("notes.txt", "r") as f:
    content=f.read()

lines= content.splitlines()
print("No of lines= ",len(lines))

words= content.split()
print("No of words= ",len(words))

print("No of characters= ",len(content))
