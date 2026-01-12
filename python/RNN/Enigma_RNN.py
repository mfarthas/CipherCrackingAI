import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader, random_split

from RNN.Enigma_Architecture import EnigmaRNN

MAX_LENGTH_GLOBAL = 115


def preprocess_text(text, max_length=MAX_LENGTH_GLOBAL):
    """
    Preprocesses the input text by converting it into a sequence of indices based on a given vocabulary.

    Args:
        text (str): The input text to be preprocessed.
        max_length (int, optional): The maximum length of the output sequence. Defaults to MAX_LENGTH_GLOBAL.

    Returns:
        list: A list of indices representing the preprocessed text.

    """
    vocab = ['[PAD]', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
             't', 'u', 'v', 'w', 'x', 'y', 'z']
    token_to_idx = {token: idx for idx, token in enumerate(vocab)}

    tokens = list(text)
    text_idx = [token_to_idx[token] for token in tokens]

    if max_length:
        if len(text_idx) < max_length:
            text_idx += [token_to_idx['[PAD]']] * (max_length - len(text_idx))
    if len(text_idx) != MAX_LENGTH_GLOBAL:
        print(f'Length of text X dataset is wrong. Length: {len(text_idx)}')
    return text_idx


def preprocess_Y_text(X_data, Y_data, max_length=MAX_LENGTH_GLOBAL):
    """
    Preprocesses the Y data by converting it into a list of token indices.

    Args:
        X_data (list): List of input sentences.
        Y_data (list): List of target keywords.
        max_length (int, optional): Maximum length of the output sequence. Defaults to MAX_LENGTH_GLOBAL.

    Returns:
        list: List of token indices representing the preprocessed Y data.
    """
    vocab = ['[PAD]', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
             't', 'u', 'v', 'w', 'x', 'y', 'z']
    token_to_idx = {token: idx for idx, token in enumerate(vocab)}

    Y_data_idx = []
    for i in range(len(Y_data)):
        position_keyword = X_data[i].find(Y_data[i])
        if position_keyword == -1:
            print(f'Keyword not found in sentence {i}')
            continue

        tokens = list(Y_data[i])
        text_idx = [token_to_idx[token] for token in tokens]

        counter_1 = 0
        counter_2 = 0
        if max_length:
            if len(text_idx) < max_length:
                for j in range(position_keyword):
                    text_idx.insert(0, token_to_idx['[PAD]'])
                    counter_1 += 1
                for j in range(150 - (position_keyword + 27)):
                    text_idx.append(token_to_idx['[PAD]'])
                    counter_2 += 1
        if len(text_idx) != 150:
            print(f'Length of text Y dataset is wrong. Length: {len(text_idx)}')
            print(f'Counter 1: {counter_1}, Counter 2: {counter_2}')
            print(f'Position keyword: {position_keyword}')
            print("X data:", X_data[i])
            print("Y data:", Y_data[i])
        Y_data_idx.append(text_idx)

    return Y_data_idx


def preprocess_Y_binary(X_data, Y_data, max_length=MAX_LENGTH_GLOBAL):
    """
    Preprocesses the Y_data by converting it into binary format based on the occurrence of keywords in X_data.

    Args:
        X_data (list): List of input texts.
        Y_data (list): List of keywords.
        max_length (int, optional): Maximum length of the binary output. Defaults to MAX_LENGTH_GLOBAL.

    Returns:
        list: List of binary outputs corresponding to each input text.
    """
    Y_binary_data = []
    for x_text, y_keyword in zip(X_data, Y_data):
        binary_output = [0] * max_length

        start_index = x_text.find(y_keyword)
        if start_index != -1:
            end_index = start_index + len(y_keyword)
            for i in range(start_index, min(end_index, max_length)):
                binary_output[i] = 1

        Y_binary_data.append(binary_output)

    return Y_binary_data


class SequenceDataset(Dataset):
    """
    A custom PyTorch dataset for sequence data.

    Args:
        X_data (list): List of input sequences.
        Y_data (list): List of target sequences.
        max_length (int, optional): Maximum length of sequences. Defaults to MAX_LENGTH_GLOBAL.

    Attributes:
        X_data (list): List of preprocessed input sequences.
        Y_data (list): List of preprocessed target sequences.
        max_length (int): Maximum length of sequences.

    Methods:
        __len__(): Returns the length of the dataset.
        __getitem__(idx): Returns the item at the given index.

    """

    def __init__(self, X_data, Y_data, max_length=MAX_LENGTH_GLOBAL):
        new_X_data = [preprocess_text(line, max_length) for line in X_data]
        self.X_data = new_X_data
        print("Preprocess X data done")
        self.Y_data = preprocess_Y_binary(X_data, Y_data, max_length)
        print("Preprocess Y data done")
        self.max_length = max_length

    def __len__(self):
        """
        Returns the length of the dataset.

        Returns:
            int: Length of the dataset.

        """
        return len(self.X_data)

    def __getitem__(self, idx):
        """
        Returns the item at the given index.

        Args:
            idx (int): Index of the item to retrieve.

        Returns:
            tuple: Tuple containing the input sequence and target sequence.

        """
        x = self.X_data[idx]
        y = self.Y_data[idx]
        return torch.tensor(x, dtype=torch.long), torch.tensor(y, dtype=torch.long)


def read_data(file_path):
    with open(file_path, 'r') as file:
        data = file.read().strip().split('\n')
    return data


def train(model, train_loader, optimizer, criterion, device):
    """
    Trains the given model using the provided data loader, optimizer, criterion, and device.

    Args:
        model (nn.Module): The model to be trained.
        train_loader (DataLoader): The data loader containing the training data.
        optimizer (Optimizer): The optimizer used for updating the model's parameters.
        criterion (Loss): The loss function used for calculating the training loss.
        device (str or torch.device): The device on which the model and data should be loaded.

    Returns:
        None
    """
    model.train()
    total_loss = 0
    for i, (X, Y) in enumerate(train_loader):
        X, Y = X.to(device), Y.to(device)
        optimizer.zero_grad()
        hidden = model.init_hidden(X.size(0), device)
        output, hidden = model(X, hidden)
        loss = criterion(output.transpose(1, 2), Y)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
        if (i + 1) % 100 == 0:
            print(f'Step {i + 1}/{len(train_loader)}, Loss: {loss.item()}')
    average_loss = total_loss / len(train_loader)
    print(f'Training Average Loss: {average_loss}')


def test(model, test_loader, criterion, device):
    """
    Function to evaluate the performance of a model on a test dataset.

    Args:
        model (torch.nn.Module): The model to be tested.
        test_loader (torch.utils.data.DataLoader): The data loader for the test dataset.
        criterion: The loss function used for evaluation.
        device (torch.device): The device on which the model and data are loaded.

    Returns:
        None
    """
    model.eval()
    total_loss = 0
    with torch.no_grad():
        for i, (X, Y) in enumerate(test_loader):
            X, Y = X.to(device), Y.to(device)
            hidden = model.init_hidden(X.size(0), device)
            output, hidden = model(X, hidden)
            loss = criterion(output.transpose(1, 2), Y)
            total_loss += loss.item()
            print(f'Test Step {i + 1}/{len(test_loader)}, Loss: {loss.item()}')
    average_loss = total_loss / len(test_loader)
    print(f'Test Average Loss: {average_loss}')


def inference(model, sentence, device):
    """
    Perform inference using the given model on the input sentence.

    Args:
        model (torch.nn.Module): The trained model to use for inference.
        sentence (str): The input sentence to encode and decode.
        device (torch.device): The device to run the inference on.

    Returns:
        None
    """
    model.eval()
    vocab = ['', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's',
             't', 'u', 'v', 'w', 'x', 'y', 'z']
    idx_to_token = {idx: token for idx, token in enumerate(vocab)}

    with torch.no_grad():
        input_tensor = torch.tensor(preprocess_text(sentence, max_length=MAX_LENGTH_GLOBAL),
                                    dtype=torch.long).unsqueeze(0).to(device)
        hidden = model.init_hidden(input_tensor.size(0), device)
        output, hidden = model(input_tensor, hidden)
        output_idx = torch.argmax(output, dim=2)
        output_tokens = [idx_to_token[idx.item()] for idx in output_idx[0]]
        output_sentence = ''.join(output_tokens)
        print(f'Input: {sentence}')
        print(f'Output: {output_sentence}')


def run_training():
    """
    Function to train the EnigmaRNN model.

    This function performs the following steps:
    1. Sets the device to CUDA if available, otherwise sets it to CPU.
    2. Reads the input and target data from files.
    3. Creates a SequenceDataset object using the input and target data.
    4. Splits the dataset into training and testing sets.
    5. Creates data loaders for the training and testing sets.
    6. Defines the model architecture, loss function, and optimizer.
    7. Trains the model for the specified number of epochs.
    8. Saves the trained model.

    Returns:
    None
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(device)
    X_data = read_data('../Datasets/paragraphs_50000_75words'
                       '/enigma_paragraphs_clean_encrypted_keyEvery100_50000_75words.txt')
    Y_data = read_data('../Datasets/paragraphs_50000_75words/50000_times_hitchhikers_encrypted_NEWEDITION.txt')

    dataset = SequenceDataset(X_data, Y_data)

    train_size = int(0.8 * len(dataset))
    test_size = len(dataset) - train_size
    train_dataset, test_dataset = random_split(dataset, [train_size, test_size])

    train_loader = DataLoader(train_dataset, shuffle=True, num_workers=2)
    test_loader = DataLoader(test_dataset, shuffle=True, num_workers=2)

    hidden_size = 256
    dropout_p = 0.2
    learning_rate = 0.002
    num_epochs = 1
    num_hidden_layers = 4
    input_size = output_size = 27

    model = EnigmaRNN(input_size, hidden_size, output_size, dropout_p, num_hidden_layers, bidirectional=True).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)

    for epoch in range(num_epochs):
        print(f'Epoch {epoch + 1}/{num_epochs}')
        train(model, train_loader, optimizer, criterion, device)
        test(model, test_loader, criterion, device)

    torch.save(model.state_dict(), '../Enigma_weights_and_loss_plots/new_y_binary.pt')


def run_inference(model_path):
    """
    Runs inference using a trained EnigmaRNN model.

    Args:
        model_path (str): The file path to the trained model.

    Returns:
        None
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    hidden_size = 256
    dropout_p = 0.2
    num_hidden_layers = 4
    input_size = output_size = 27

    model = EnigmaRNN(input_size, hidden_size, output_size, dropout_p, num_hidden_layers, bidirectional=True)
    model.load_state_dict(torch.load(model_path, map_location=device))
    model.to(device)

    while True:
        sentence = input("Enter a sentence for inference (or 'exit' to quit): ")
        if sentence.lower() == 'exit':
            break
        inference(model, sentence, device)


if __name__ == "__main__":
    # Uncomment the line below to run inference
    # run_inference('../Enigma_weights_and_loss_plots/paragraph_dataset_50000_15words.pt')

    # Uncomment the line below to run training
    run_training()
