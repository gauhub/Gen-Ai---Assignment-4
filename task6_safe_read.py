# task6_safe_read.py

import os

def task6():
    filename = input("Enter filename to open: ")

    if os.path.exists(filename):
        with open(filename, "r") as file:
            print("Task 6 Output:")
            print(file.read())
    else:
        print("File not found. Please check the filename.")

if __name__ == "__main__":
    task6()
