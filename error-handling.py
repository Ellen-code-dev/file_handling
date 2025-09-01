

def read_user_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as file:
            print("\nFile content:\n")
            print(file.read())

    except FileNotFoundError:
        print("Error: File not found. Please check the filename.")
    except PermissionError:
        print("Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    read_user_file()
