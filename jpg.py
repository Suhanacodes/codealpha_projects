import os
import shutil

source_folder ="source_images"
destination_folder ="jpg_images"

#Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        shutil.move(
            os.path.join(source_folder,file),
            os.path.join(destination_folder,file)
            )
print("All .jpg files moved successfully ! ")

        
