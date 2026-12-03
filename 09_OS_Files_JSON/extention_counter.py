import os

extention_count={}
for root,dirs,files in os.walk("C:\\Users\\HP\\Downloads\\extension_counter_dummy_files\\extension_counter_dummy_files"):
    for file in files:
        extention= os.path.splitext(file)[1]
        extention_count[extention]= extention_count.get(extention,0)+1

print(extention_count)
