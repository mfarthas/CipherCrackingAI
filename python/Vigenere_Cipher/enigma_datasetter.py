import random
import re


def load_data():
    with open('Hitchhikers Guide to the Galaxy.txt', 'r', encoding='utf-8') as f:
        text = f.read()
    return text


def generate_dataset(num_sentences, sentence_length, words):
    dataset = []
    for j in range(num_sentences):
        position_HHGTTG = random.randint(0, sentence_length)
        HHGTTG = "hitchhikersguidetothegalaxy"
        sentence = ""
        for i in range(sentence_length):
            if i == position_HHGTTG:
                sentence += HHGTTG
                continue
            next_word = random.choice(words)
            sentence += next_word
        if position_HHGTTG == sentence_length:
            sentence += HHGTTG

        dataset.append(sentence)
    return dataset


# Parameters
dataset_size = 50000
sentence_lengths = 15

text = load_data()
words = re.findall(r'\b\w{2,}\b', text)
dataset = generate_dataset(dataset_size, sentence_lengths, words)

# Save the dataset to a file
with open('../Datasets/paragraphs_50000_15words/enigma_paragraphs_15words.txt', 'w') as f:
    for sentence in dataset:
        f.write("%s\n" % sentence)

print("Dataset created and saved to enigma_paragraphs_75words_test.txt")
