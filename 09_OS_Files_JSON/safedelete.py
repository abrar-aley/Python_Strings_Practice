import os

def safe_Delete(pathh):
    if os.path.exists(pathh) and os.path.isfile(pathh):
        os.remove(pathh)
        print("Deleted!")
    else:
        print("Path not found or path is not a file error!!!")

path1= "C:\\Users\\HP\\Downloads\\extension_counter_dummy_files\\extension_counter_dummy_files\\calculator.py"
path2= "C:\\Users\\HP\\Downloads\\extension_counter_dummy_files\\extension_counter_dummy_files\\junkfolder2"

safe_Delete(path1)
safe_Delete(path2)





