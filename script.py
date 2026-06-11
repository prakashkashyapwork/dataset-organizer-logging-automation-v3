import os
import shutil
import csv
from datetime import datetime
# INPUT folder
input_folder = "input_files"

# OUTPUT folder
output_folder = "organized_files"

# Create output folder
os.makedirs(output_folder, exist_ok=True)

# Read all files
files = os.listdir(input_folder)

# Create category folders
images_path = os.path.join(output_folder, "Images")
pdfs_path = os.path.join(output_folder, "PDFs")
texts_path = os.path.join(output_folder, "Texts")

os.makedirs(images_path, exist_ok=True)
os.makedirs(pdfs_path, exist_ok=True)
os.makedirs(texts_path, exist_ok=True)

# Create logs folder
log_folder = "logs"
os.makedirs(log_folder, exist_ok=True)

log_file = os.path.join(log_folder, "log.csv")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Create CSV header only once
if not os.path.exists(log_file):
    with open(log_file, "w", newline="") as csv_file:
        writer = csv.writer(csv_file)

        writer.writerow([
            "timestamp",
            "original_name",
            "new_name",
            "category",
            "destination_path"
        ])

# Image counter
image_counter = 1

# Process files
for filename in files:

    source_path = os.path.join(input_folder, filename)

    # Skip folders
    if os.path.isdir(source_path):
        continue

    # File extension
    ext = filename.lower().split(".")[-1]

    # IMAGE FILES
    if ext in ["jpg", "jpeg", "png"]:

        category = "Images"

        new_name = f"PIC_{image_counter}.{ext}"

        destination_path = os.path.join(images_path, new_name)

        image_counter += 1

    # PDF FILES
    elif ext == "pdf":

        category = "PDFs"

        destination_path = os.path.join(pdfs_path, filename)

    # TEXT FILES
    elif ext == "txt":

        category = "Texts"

        destination_path = os.path.join(texts_path, filename)

    else:
        print(f"Skipped unsupported file: {filename}")
        continue

    # Move file
    shutil.move(source_path, destination_path)

    print(f"Moved: {filename} -> {destination_path}")

    # Final file name after move
    final_name = os.path.basename(destination_path)

    # Write log entry
    with open(log_file, "a", newline="") as csv_file:
        writer = csv.writer(csv_file)

        writer.writerow([
            timestamp,
            filename,
            final_name,
            category,
            destination_path
        ])

print("\nFILES MOVED SUCCESSFULLY ☺")