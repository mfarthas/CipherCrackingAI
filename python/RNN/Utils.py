import re

from torch.nn.utils.rnn import pad_sequence


def load_data(enc_path, dec_path):
    with open(enc_path, 'r', encoding='utf-8') as f:
        enc_text = f.read().lower()
    with open(dec_path, 'r', encoding='utf-8') as f:
        dec_text = f.read().lower()
    return enc_text, dec_text


def collate_fn_RNN(batch):
    """
    Collate function for RNN model.

    Args:
        batch (list): A list of tuples containing encoder and decoder sequences.

    Returns:
        tuple: A tuple containing the padded encoder sequences and padded decoder sequences.
    """
    enc_seqs, dec_seqs = zip(*batch)
    enc_seqs = pad_sequence(enc_seqs, batch_first=True)
    dec_seqs = pad_sequence(dec_seqs, batch_first=True)
    return enc_seqs, dec_seqs


def adjust_learning_rate(optimizer, epoch, batch_idx, total_batches, base_lr, last_lr, num_epochs):
    lr = base_lr - (base_lr - last_lr) * (batch_idx + epoch * total_batches) / (num_epochs * total_batches)
    for param_group in optimizer.param_groups:
        param_group['lr'] = lr


def main():
    # Use a context manager to ensure the file is properly closed after reading
    with open("python/Datasets/enigma_paragraphs_250words.txt", "r") as text:
        for i, line in enumerate(text):
            if len(re.findall(r'hitchhikersguidetothegalaxy', line)) < 1:
                print('missing keyword at index', i)
                print(line)

    print('done')


if __name__ == "__main__":
    main()
