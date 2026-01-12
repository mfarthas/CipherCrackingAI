import torch
from torch.utils.data import Dataset


class TextDataset(Dataset):
    """
    A custom dataset class for handling text data.

    Args:
        enc_text (Tensor): The list of encoded input texts.
        dec_text (Tensor): The list of encoded target texts.
        seq_length (int): The length of the input and target sequences.

    Attributes:
        enc_text (list): The list of encoded input texts.
        dec_text (list): The list of encoded target texts.
        seq_length (int): The length of the input and target sequences.
    """

    def __init__(self, enc_text, dec_text, seq_length):
        self.enc_text = preprocess_text(enc_text)
        self.dec_text = preprocess_text(dec_text)
        self.seq_length = seq_length

    def __len__(self):
        return len(self.enc_text) - self.seq_length

    def __getitem__(self, index):
        output = (self.enc_text[index:index + self.seq_length],
                  self.dec_text[index:index + self.seq_length])
        return output


def preprocess_text(text):
    """
    Preprocesses the given text by converting it into a tensor of token indices.

    Args:
        text (str): The input text to be preprocessed.

    Returns:
        torch.Tensor: A tensor containing the token indices of the preprocessed text.
    """
    tokens = list(text)
    vocab = sorted(set(tokens))
    token_to_idx = {token: idx for idx, token in enumerate(vocab)}
    text_idx = [token_to_idx[token] for token in tokens]
    output = torch.tensor(text_idx, dtype=torch.long)
    return output
