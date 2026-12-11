import os

os.chdir("D:\\Learnings\\SANDBOX")

chunk_size= 4096
with open("Sunflower.jpg","rb") as ir:
    with open("sunflower_copy.jpg","wb") as iw:
        chunk= ir.read(chunk_size)
        while(len(chunk)>0):
            iw.write(chunk)
            chunk=ir.read(chunk_size)

print(os.stat("D:\\Learnings\\SANDBOX\\Sunflower.jpg"))
print("----------------------------------------")
print(os.stat("D:\\Learnings\\SANDBOX\\sunflower_copy.jpg"))