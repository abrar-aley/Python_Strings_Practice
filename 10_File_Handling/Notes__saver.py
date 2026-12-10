import os

os.chdir("D:\\Learnings\\SANDBOX")

sentence= input("Enter a sentence: ")
sen= "\n"+sentence

with open("notes.txt","a") as f:
    f.write(sen)
