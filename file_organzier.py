import os
import shutil

def organize_files(folder_path):
    summary = {}

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path , filename)
        if os.path.isfile(file_path):
            ext = filename.split('.')[-1].lower()

            #if file has no extension , call it others
            if ext == filename:
                ext = "others"
            ext_folder = os.path.join(folder_path, ext)
            if not os.path.exists(ext_folder):
                os.makedirs(ext_folder)

            shutil.move(file_path, os.path.join(ext_folder, filename))

            #update the count
            summary[ext] = summary.get(ext, 0) +1 #summary is a dictionary word where keys=extension and values=how many files were moved
#get(ext,0)means if extension exists take its value, if doesnot, go for zero, then we +1 every time a file if that ext is moved
    #print the summary
    print("\n summary of organized files:")
    for ext, count in summary.items():
        print(f" {count} file(s) moved to {ext}/folder") #formatted string f before the string lets u put the variables directly inside {}

print("choose an option:")
print("1. Create test folder with sample files")
print("2. Organize an existing folder")

choice= input("Enter your choice (1/2):")

if choice == "1":
    folder= os.path.expanduser("~/Desktop/Testfiles")
    os.makedirs(folder, exist_ok=True)
    file_names = ["notes.txt", "image.png", "report.pdf", "music.mp3"]
    for name in file_names:
        file_path = os.path.join(folder,name)
        with open(file_path, "w") as f:
            f.write(f"This is a sample {name} file.")
    organize_files(folder)

elif choice == "2":
    folder = input("Enter the folder path:")
    organize_files(folder)
else:
    print("Invalid choice , enter 1 or 2")