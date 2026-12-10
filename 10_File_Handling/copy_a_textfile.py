import os

os.chdir("D:\\Learnings\\SANDBOX")

with open("notes.txt","r") as rf:
    with open("notes_copy.txt", "w") as wf:
        for line in rf:
            wf.write(line)