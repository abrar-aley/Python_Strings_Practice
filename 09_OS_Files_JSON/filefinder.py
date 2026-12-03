import os

print("Lets find your file")
file= input("Enter file name: ")
folder= input("Enter starting folder: ")

found=False
for r,d,f in os.walk(folder):
    for F in f:
        if F==file:
            print(r,"\\",F)
            found=True

if found==False:
    print("Not found!!")