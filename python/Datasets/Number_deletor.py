import re

# Define the input and output file names
input_file_name = 'paragraphs_50000_15words/enigma_paragraphs_15words.txt'
output_file_name = 'paragraphs_50000_15words/enigma_paragraphs_clean_15words.txt'

# Open the input file and the output file
with open(input_file_name, 'r') as infile, open(output_file_name, 'w') as outfile:
    for line in infile:
        # Remove all numbers from the line using regex
        cleaned_line = re.sub(r'\d', '', line)
        # Write the cleaned line to the output file
        outfile.write(cleaned_line)

print(f"File '{output_file_name}' has been created with numbers removed from sentences.")
