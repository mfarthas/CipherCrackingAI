# Define the file name containing the dataset
file_name = 'enigma_sentences/enigma_sentences_clean_50000_encrypted_keyEvery100.txt'

# Initialize a variable to keep track of the maximum length
max_length = 0

# Open the file and read through each line
with open(file_name, 'r') as file:
    for line in file:
        # Strip the newline character and calculate the length of the line
        line_length = len(line.strip())
        # Update max_length if the current line is longer
        if line_length > max_length:
            max_length = line_length

# Output the length of the longest line
print(f"The length of the longest sentence is: {max_length}")
