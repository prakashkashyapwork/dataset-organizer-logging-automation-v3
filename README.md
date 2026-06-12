# Dataset Organizer V3 - Logging Edition

## Overview

Dataset Organizer V3 is a Python automation project that organizes files into category folders, automatically renames image files, and maintains a detailed log of all processed files.

This version extends V2 by introducing CSV logging and timestamp tracking.

## Features

* Organizes files by extension
* Creates category folders automatically
* Renames image files sequentially
* Supports JPG, JPEG, PNG, PDF, and TXT files
* Generates a CSV log file automatically
* Records processing timestamp
* Tracks original file names and renamed file names
* Stores destination paths for future rollback support

## Folder Structure

dataset_organizer_v3_logging/

├── input_files/

├── organized_files/

│ ├── Images/

│ ├── PDFs/

│ └── Texts/

├── logs/

│ └── log.csv

├── script.py

├── README.md

└── .gitignore

## Log File Example

timestamp,original_name,new_name,category,destination_path

2026-06-12 18:30:25,image_1.jpg,image_1.jpg,Images,organized_files/Images/image_1.jpg

## Technologies Used

* Python
* os module
* shutil module
* csv module
* datetime module

## Future Improvements

* Rollback / Undo System
* Custom Naming Prefixes
* Duplicate File Detection
* GUI Version
* AI-Based File Classification

## Author

Prakash Kashyap
Python Automation Engineer (Learning Journey)
