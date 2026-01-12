with open("paragraphs_50000_15words/enigma_paragraphs_clean_15words.txt", "r", newline='\n') as decrypted_lines:
    dec_lines = decrypted_lines.read().strip().split('\r\n')

position_list = []
for line in dec_lines:
    position = line.find("hitchhikersguidetothegalaxy")
    if position == -1:
        print(f'Keyword not found in sentence {line}')
        continue
    position_list.append(position)

with open("paragraphs_50000_15words/enigma_paragraphs_clean_encrypted_keyEvery100_50000_15words.txt", "r",
          newline='\n') as encrypted_lines:
    enc_lines = encrypted_lines.read().strip().split('\r\n')

hitchhiker_list = []
for i in range(len(position_list)):
    hitchhiker = enc_lines[i][position_list[i]:position_list[i] + 27]
    hitchhiker_list.append(hitchhiker)

output_file_path = "paragraphs_50000_15words/50000_times_hitchhikers_encrypted_NEWEDITION.txt"

with open(output_file_path, 'w') as file:
    for string in hitchhiker_list:
        file.write(string + '\n')

print(f"Strings have been written to {output_file_path}")
