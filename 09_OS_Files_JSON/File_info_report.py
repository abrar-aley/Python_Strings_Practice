import os
import datetime

os.chdir("D:\\Learnings\\Python-for-Automation\\09_OS_Files_JSON")
fileInfo= os.stat("safe_path__builder.py")
print("safe_path__builder.py | ",fileInfo.st_size," kb | ",datetime.datetime.fromtimestamp(fileInfo.st_mtime))
