import os

homefolder= os.environ.get("USERPROFILE")
print("HOMEFOLDER= ",homefolder)

try:
    print(os.environ["MY-VARIABLE"])
except KeyError:
    print("The environment variable doesnt exist!!")

print("using os.get()", os.environ.get("MY-VARIABLE"))

print("First five environment variables")

for variable in list(os.environ)[:5]:
    print(variable)