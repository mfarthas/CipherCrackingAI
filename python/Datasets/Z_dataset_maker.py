def vigenere_encrypt(plaintext, key):
    """Encrypt the plaintext using the Vigenère cipher with the given key."""
    encrypted = []
    key_length = len(key)
    for i, char in enumerate(plaintext):
        if char.isalpha():
            shift = ord(key[i % key_length]) - ord('a')
            encrypted_char = chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
            encrypted.append(encrypted_char)
        else:
            encrypted.append(char)
    return ''.join(encrypted)


# Define the number of times to write the string
number_of_times = 50000  # You can set this to any number you desire

# Define the string to be written
string_to_write = "hitchhikersguidetothegalaxy"

# Open the file in write mode (this will create the file if it doesn't exist)
with open("paragraphs_50000_15words/50000_times_hitchhikers.txt", "w") as file:
    # Write the string the specified number of times, each on a new line
    for _ in range(number_of_times):
        file.write(string_to_write + "\n")

with open("paragraphs_50000_15words/enigma_paragraphs_clean_keys_keyEvery100_50000_15words.txt", "r",
          newline='\n') as keys_file:
    keys = keys_file.readlines()
    keys = [key.strip() for key in keys]

with open("paragraphs_50000_15words/50000_times_hitchhikers.txt", 'r', newline='\n') as file:
    key_word = file.read().strip().split('\r\n')

    for i in range(number_of_times):
        encrypted = vigenere_encrypt(key_word[i], keys[i])
        with open("paragraphs_50000_75words/50000_times_hitchhikers_encrypted.txt", "a") as new_dataset:
            new_dataset.write(encrypted + "\n")

print(f"Successfully wrote '{string_to_write}' {number_of_times} times to '50000_times_hitchhikers_encrypted.txt'.")
