def vigenere_cipher(text, cipher_key, cryp_mode='encrypt or decrypt'):
    # Mapping characters to their indices, which makes the process O(1).
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    char_to_index = {char: index for index, char in enumerate(alphabet)}

    text = text.lower()
    cipher_key = cipher_key.lower()

    # Precompute key indices, this gets rid of the constant loop backs.
    key_indices = [char_to_index[char] for char in cipher_key]
    current_key_index = 0

    # Initialize a list to collect result characters.
    result_chars = []

    for char in text:
        if char in char_to_index:
            if cryp_mode == 'encrypt':
                result_index = (char_to_index[char] + key_indices[current_key_index]) % 26
            elif cryp_mode == 'decrypt':
                result_index = (char_to_index[char] - key_indices[current_key_index]) % 26
            else:
                raise ValueError("Invalid mode. Choose 'encrypt' or 'decrypt'.")

            result_chars.append(alphabet[result_index])
            current_key_index += 1
            if current_key_index == len(cipher_key):
                current_key_index = 0

    # Join and return the result characters as a string.
    return ''.join(result_chars)


def process_text_file(input_text_file_path, key, mode):
    if mode not in ['encrypt', 'decrypt']:
        print("Invalid mode. Choose 'encrypt' or 'decrypt'.")
        return

    # Determine the output file name based on the mode
    if mode == 'encrypt':
        output_file_path = input_text_file_path.rsplit('.', 1)[0] + '_encrypted.txt'
    else:
        output_file_path = input_text_file_path.rsplit('.', 1)[0] + '_decrypted.txt'

    # Read the input_text file
    try:
        with open(input_text_file_path, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Error: The file {input_text_file_path} was not found.")
        return
    except IOError as e:
        print(f"Error reading file {input_text_file_path}: {e}")
        return

    # Encrypt or decrypt the text
    processed_text = vigenere_cipher(text, key, mode)

    # Write the processed text to the output file
    try:
        with open(output_file_path, 'w', encoding='utf-8') as file:
            file.write(processed_text)
        print(f"Successfully processed {input_text_file_path} and saved the result to {output_file_path}.")
    except IOError as e:
        print(f"Error writing to file {output_file_path}: {e}")


# Example usage
key = "newkey"
mode = "decrypt"
input_file_path = "../Datasets/Hitchhikers Guide to the Galaxy_encrypted_KEY_newkey.txt"

# Call the function with the example usage
process_text_file(input_file_path, key, mode)
