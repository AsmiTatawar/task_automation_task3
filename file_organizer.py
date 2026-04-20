import os
import shutil

source_folder = "source_folder"
destination_folder = "destination_folder"

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

files = os.listdir(source_folder)

moved_files = 0

for file in files:
    if file.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)
        print(f"Moved: {file}")
        moved_files += 1

print(f"\n✅ Total files moved: {moved_files}")