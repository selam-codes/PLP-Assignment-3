def read_and_modify_file():
    try:
        input_filename = input("Enter the filename to read from: ")

        with open(input_filename, 'r') as file:
            content = file.read()

        modified_content = content.upper()

        output_filename = "modified_" + input_filename

        with open(output_filename, 'w') as file:
            file.write(modified_content)

        print(f"File has been successfully read and written to '{output_filename}'.")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied while accessing the file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

read_and_modify_file()
