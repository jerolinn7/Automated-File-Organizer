import os
import shutil

print("WELCOME TO AUTOMATED FILE ORGANIZER")

folder = "MyFiles"

os.makedirs(folder, exist_ok=True)

print("Upload your files:")

from google.colab import files

uploaded = files.upload()

for filename in uploaded.keys():
    shutil.move(filename, os.path.join(folder, filename))

for filename in os.listdir(folder):

    file_path = os.path.join(folder, filename)

    if os.path.isfile(file_path):

        extension = filename.split(".")[-1].lower()

        if extension in ["jpg", "png", "jpeg"]:
            category = "Images"

        elif extension in ["pdf", "docx", "txt"]:
            category = "Documents"

        elif extension in ["mp3", "wav"]:
            category = "Audio"

        elif extension in ["mp4"]:
            category = "Videos"

        else:
            category = "Others"

        category_path = os.path.join(folder, category)

        os.makedirs(category_path, exist_ok=True)

        shutil.move(file_path, os.path.join(category_path, filename))

print("\nFiles organized successfully!")

print("\nOrganized folders:")

for folder_name in os.listdir(folder):
    print(folder_name)
