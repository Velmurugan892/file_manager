import os

def create_file():
    filename = input("Enter filename to create: ")
    if os.path.exists(filename):
        print("File already exists!")
    else:
        with open(filename, "w") as f:
            print(f"File '{filename}' created successfully.")

def insert_into_file():
    filename = input("Enter filename to insert content: ")
    if not os.path.exists(filename):
        print("File not found!")
        return
    content = input("Enter text to insert: ")
    with open(filename, "w") as f:
        f.write(content)
    print("Content inserted successfully (old content overwritten).")

def replace_in_file():
    filename = input("Enter filename to replace text: ")
    if not os.path.exists(filename):
        print("File not found!")
        return
    old = input("Enter word to replace: ")
    new = input("Enter new word: ")
    with open(filename, "r") as f:
        data = f.read()
    data = data.replace(old, new)
    with open(filename, "w") as f:
        f.write(data)
    print(f"Replaced all occurrences of '{old}' with '{new}'.")

def append_to_file():
    filename = input("Enter filename to append content: ")
    if not os.path.exists(filename):
        print("File not found!")
        return
    content = input("Enter text to append: ")
    with open(filename, "a") as f:
        f.write("\n" + content)
    print("Content appended successfully.")

def read_file():
    filename = input("Enter filename to read: ")
    if not os.path.exists(filename):
        print("File not found!")
        return
    with open(filename, "r") as f:
        print("\n--- File Content ---")
        print(f.read())
        print("-------------------")

def rename_file():
    old_name = input("Enter current filename: ")
    if not os.path.exists(old_name):
        print("File not found!")
        return
    new_name = input("Enter new filename: ")
    os.rename(old_name, new_name)
    print(f"File renamed from '{old_name}' to '{new_name}'.")

def delete_file():
    filename = input("Enter filename to delete: ")
    if not os.path.exists(filename):
        print("File not found!")
        return
    os.remove(filename)
    print(f"File '{filename}' deleted successfully.")

def get_cwd():
    print("Current Working Directory:", os.getcwd())

def change_cwd():
    path = input("Enter new directory path: ")
    try:
        os.chdir(path)
        print("Directory changed to:", os.getcwd())
    except FileNotFoundError:
        print("Invalid directory!")

def menu():
    while True:
        print("\n===== File Handling Console Application =====")
        print("1. Create File")
        print("2. Insert into File")
        print("3. Replace in File")
        print("4. Append to File")
        print("5. Read from File")
        print("6. Rename File")
        print("7. Delete File")
        print("8. Get Current Working Directory")
        print("9. Change Working Directory")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_file()
        elif choice == "2":
            insert_into_file()
        elif choice == "3":
            replace_in_file()
        elif choice == "4":
            append_to_file()
        elif choice == "5":
            read_file()
        elif choice == "6":
            rename_file()
        elif choice == "7":
            delete_file()
        elif choice == "8":
            get_cwd()
        elif choice == "9":
            change_cwd()
        elif choice == "0":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

# Run the program
if __name__ == "__main__":
    menu()
