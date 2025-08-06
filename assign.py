
# Question 1
# This script reads a file named input.txt, modifies its content, and writes the result to output.txt.

# Open and read the contents of input.txt
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify the content (example: convert to uppercase)
modified_content = content.upper()

# Write the modified content to output.txt
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("Modified file has been created as output.txt.")
# Note: Ensure that input.txt exists in the same directory asgit i this script before running it. 

input.txt
# If input.txt does not exist, the script will raise a FileNotFoundError.


# Question 2
# This script prompts the user for a filename, reads its content, modifies it, and writes the result to output.txt.
# converting it to uppercase. If the file does not exist, it will handle the error gracefully
# and inform the user.
# and create output.txt with the modified content.
def read_and_modify_file():
    filename = input("Enter the name of the file to read: ")

    try:
        with open(filename, "r") as infile:
            content = infile.read()

        modified_content = content.upper()

        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("Success! Modified content written to output.txt.")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except IOError:
        print(f"Error: Could not read the file '{filename}'.")

# Call the function to execute the file reading and modification
read_and_modify_file()





