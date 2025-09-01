

# Open an input file and create an output file with modifications
def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        # Example modification: make everything uppercase
        modified_content = content.upper()

        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to {output_file}")

    except FileNotFoundError:
        print("Error: Input file does not exist.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Example usage
if __name__ == "__main__":
    modify_file("sample.txt", "modified_sample.txt")
