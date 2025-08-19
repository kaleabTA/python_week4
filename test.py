# Ask user for input file
filename = input("Enter the filename to read: ")

try:
    # Try to open the file
    with open(filename, "r") as infile:
        text = infile.read()
    
    # Process the text
    word_count = len(text.split())
    uppercase_text = text.upper()
    
    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.write(uppercase_text + "\n")
        outfile.write(f"\nWord Count: {word_count}\n")
    
    print("✅ output.txt has been created successfully!")

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' does not exist.")
except IOError:
    print(f"❌ Error: Could not read the file '{filename}'.")
