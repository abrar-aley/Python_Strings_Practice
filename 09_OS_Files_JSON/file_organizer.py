
import os

folder = "C:\\Users\\HP\\Downloads\\extension_counter_dummy_files\\extension_counter_dummy_files"

files = os.listdir(folder)

document_extensions = [
    ".txt", ".doc", ".docx", ".pdf", ".rtf",
    ".odt", ".md", ".html", ".xml"
]

code_extensions = [
    ".py", ".cpp", ".c", ".java", ".js",
    ".ts", ".php", ".cs", ".css", ".sql",
    ".ipynb", ".sh", ".bat"
]

# Create destination folders
for name in ["Documents", "Code", "Others"]:
    os.makedirs(os.path.join(folder, name), exist_ok=True)

for file in files:
    source = os.path.join(folder, file)

    if os.path.isfile(source):
        extension = os.path.splitext(file)[1].lower()

        if extension in document_extensions:
            destination = os.path.join(folder, "Documents", file)

        elif extension in code_extensions:
            destination = os.path.join(folder, "Code", file)

        else:
            destination = os.path.join(folder, "Others", file)

        os.rename(source, destination)

print("Done! Files organized successfully!")
