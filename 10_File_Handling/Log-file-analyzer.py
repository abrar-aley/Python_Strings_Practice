import os

os.chdir("D:/Learnings/sandbox")

log_type = {"INFO": 0, "ERROR": 0, "WARNING": 0}

with open("log.txt", "r") as f:
    for line in f:
        for key in log_type:
            if line.startswith(key):
                log_type[key] += 1

with open("report.txt", "w") as f:
    for key, value in log_type.items():
        f.write(key + ": " + str(value) + "\n")
