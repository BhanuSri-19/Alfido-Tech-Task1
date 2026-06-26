# File Handling and Automation in Python
# 1. Read and write text files
# 2. Read CSV files
# 3. Rename, move, and delete files
# 4. Handle errors using try-except


import os
import shutil
import csv

try:
    # -----------------------------
    # Create a sample text file
    # -----------------------------
    with open("sample.txt", "w") as file:
        file.write("Welcome to Python File Handling.\n")
        file.write("This file is created for automation practice.")

    print("sample.txt created successfully.")

    # -----------------------------
    # Read the text file
    # -----------------------------
    with open("sample.txt", "r") as file:
        content = file.read()

    print("\nContents of sample.txt:")
    print(content)

    # -----------------------------
    # Write copied content to new file
    # -----------------------------
    with open("output.txt", "w") as file:
        file.write(content)

    print("\nData copied to output.txt")

    # -----------------------------
    # Create a sample CSV file
    # -----------------------------
    with open("students.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["ID", "Name", "Marks"])
        writer.writerow([101, "Alice", 90])
        writer.writerow([102, "Bob", 85])

    print("\nstudents.csv created.")

    # -----------------------------
    # Read CSV file
    # -----------------------------
    print("\nReading CSV File:")

    with open("students.csv", "r") as csvfile:
        reader = csv.reader(csvfile)

        for row in reader:
            print(row)

    # -----------------------------
    # Rename output.txt
    # -----------------------------
    os.rename("output.txt", "renamed_output.txt")
    print("\nFile renamed successfully.")

    # -----------------------------
    # Create destination folder
    # -----------------------------
    os.makedirs("Backup", exist_ok=True)

    # -----------------------------
    # Move renamed file
    # -----------------------------
    shutil.move("renamed_output.txt", "Backup/renamed_output.txt")
    print("File moved to Backup folder.")

    # -----------------------------
    # Delete sample.txt
    # -----------------------------
    os.remove("sample.txt")
    print("sample.txt deleted successfully.")

except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

except Exception as e:
    print("Unexpected Error:", e)