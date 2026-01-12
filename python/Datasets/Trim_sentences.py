# Define the input and output file names
input_file_name = 'enigma_sentences/enigma_sentences_clean_50000_encrypted_keyEvery100.txt'
output_file_name = 'enigma_sentences/enigma_sentences_clean_50000_encrypted_trimmed_keyEvery100.txt'

# Open the input file and the output file
with open(input_file_name, 'r') as infile, open(output_file_name, 'w') as outfile:
    for line in infile:
        # Trim the line to the first 27 characters
        trimmed_line = line[:27]
        # Write the trimmed line to the output file
        outfile.write(trimmed_line + '\n')

print(f"Trimmed lines have been saved to '{output_file_name}'.")
