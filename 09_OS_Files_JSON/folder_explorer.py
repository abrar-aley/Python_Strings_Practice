import os

totalFolder=0
totalfile=0
total_size=0

for root,dirs,files in os.walk("C:\\Users\\HP\\Downloads\\extension_counter_dummy_files"):
    fileC=0
    print("Folder",os.path.split(root)[1])
    for file in files:
        fileC+=1
        info= os.stat(root)
        total_size+=info.st_size
        

    print("No of files: ",fileC)

    totalFolder+=1
    totalfile+=fileC

print("Total Folders: ",totalFolder)
print("Total files: ",totalfile)



print("Total size: ",total_size/1000," Mb")