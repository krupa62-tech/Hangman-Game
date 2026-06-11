# Import required modules
import os
import shutil

# Source folder path (where jpg files exist)
source_folder = "source_images"

# Destination folder path
destination_folder = "moved_images"

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Loop through all files in source folder
for file_name in os.listdir(source_folder):

    # Check if file ends with .jpg
    if file_name.endswith(".jpg"):

        # Create full source path
        source_path = os.path.join(source_folder, file_name)

        # Create full destination path
        destination_path = os.path.join(destination_folder, file_name)

        # Move file
        shutil.move(source_path, destination_path)

        print(f"{file_name} moved successfully!")

print("All JPG files moved.")