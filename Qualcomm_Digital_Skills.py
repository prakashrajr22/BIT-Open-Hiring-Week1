print("DIGITAL FILE ORGANIZER")
print("----------------------")

files = ["report.pdf", "photo.jpg", "notes.txt",
         "project.py", "presentation.pptx"]

documents = []
images = []
programs = []
others = []

for file in files:
    if file.endswith(".pdf") or file.endswith(".txt") or file.endswith(".pptx"):
        documents.append(file)
    elif file.endswith(".jpg") or file.endswith(".png"):
        images.append(file)
    elif file.endswith(".py"):
        programs.append(file)
    else:
        others.append(file)

print("Documents:", documents)
print("Images:", images)
print("Programs:", programs)
print("Other files:", others)