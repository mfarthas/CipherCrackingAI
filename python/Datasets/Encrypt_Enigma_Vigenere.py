import random
import string


def generate_random_key(max_length=15):
    """Generate a random key with a length between 1 and max_length."""
    length = random.randint(1, max_length)
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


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


# Define the input and output file names
input_file_name = 'paragraphs_50000_15words/enigma_paragraphs_clean_15words.txt'
encrypted_file_name = 'paragraphs_50000_15words/enigma_paragraphs_clean_encrypted_keyEvery100_50000_15words.txt'
keys_file_name = 'paragraphs_50000_15words/enigma_paragraphs_clean_keys_keyEvery100_50000_15words.txt'

# Open the input file and the output files
with open(input_file_name, 'r') as infile, \
        open(encrypted_file_name, 'w') as encrypted_file, \
        open(keys_file_name, 'w') as keys_file:
    key = generate_random_key()
    sentence_count = 0

    for line in infile:
        if sentence_count == 100:
            key = generate_random_key()
            sentence_count = 0

        sentence = line.strip().lower()
        encrypted_sentence = vigenere_encrypt(sentence, key)
        # Write the encrypted sentence to the output file
        encrypted_file.write(encrypted_sentence + '\n')
        # Write the current key to the keys file
        keys_file.write(key + '\n')

        sentence_count += 1

print(f"Encrypted sentences have been saved to '{encrypted_file_name}'.")
print(f"Keys have been saved to '{keys_file_name}'.")
