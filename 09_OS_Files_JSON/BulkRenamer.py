import os

folder= "D:\\OSFILEMAER"

os.chdir(folder)
print(os.getcwd())
for i in range(1,11):
    with open("file0"+str(i)+".txt", "w") as f:
        pass

for i in range(1,11):
    os.rename(
        os.path.join(folder,"file0"+str(i)+".txt"),
        os.path.join(folder,"report0"+str(i)+".txt")
    )



