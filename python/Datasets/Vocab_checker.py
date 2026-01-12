# Define the file name containing the dataset
file_name = 'paragraphs_50000_75words/enigma_paragraphs_clean_encrypted_keyEvery100_50000_75words.txt'

# Initialize a set to keep track of the unique characters
unique_characters = set()

# Open the file and read through each line
with open(file_name, 'r') as file:
    for line in file:
        # Convert the line to lowercase and update the set with characters
        unique_characters.update(line.strip().lower())

# Convert the set to a sorted list for better readability
unique_characters = sorted(unique_characters)

# Output the unique characters
print("The unique characters in the dataset are:")
print(unique_characters)
print("Amount of unique characters:", len(unique_characters))
