import time

import torch
import torch.nn as nn
from torch import optim
from torch.utils.data import DataLoader, random_split

from TextDataset import TextDataset
from Utils import load_data, adjust_learning_rate, collate_fn_RNN


class SmallRNN(nn.Module):
    """
    A small recurrent neural network (RNN) model.

    Args:
        input_size (int): The size of the input vocabulary.
        hidden_size (int): The size of the hidden state.
        output_size (int): The size of the output.
        dropout_p (float): The probability of dropout.
        num_layers (int): The number of layers in the LSTM.
        bidirectional (bool, optional): If True, the LSTM is bidirectional. Default is False.

    Attributes:
        bidirectional (bool): If True, the LSTM is bidirectional.
        hidden_size (int): The size of the hidden state.
        num_layers (int): The number of layers in the LSTM.
        num_directions (int): The number of directions (1 for unidirectional, 2 for bidirectional).
        embedding (nn.Embedding): The embedding layer.
        lstm (nn.LSTM): The LSTM layer.
        fc (nn.Linear): The fully connected layer.
        dropout (nn.Dropout): The dropout layer.

    Methods:
        forward(input_text, hidden): Performs a forward pass of the model.
        init_hidden(batch_size, device): Initializes the hidden and cell states.

    """

    def __init__(self, input_size, hidden_size, output_size, dropout_p, num_layers, bidirectional=False):
        super(SmallRNN, self).__init__()
        self.bidirectional = bidirectional
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.num_directions = 2 if bidirectional else 1

        self.embedding = nn.Embedding(input_size, hidden_size)
        self.lstm = nn.LSTM(hidden_size, hidden_size, num_layers=num_layers, batch_first=True,
                            bidirectional=bidirectional)
        self.fc = nn.Linear(hidden_size * self.num_directions, output_size)
        self.dropout = nn.Dropout(dropout_p)

    def forward(self, input_text, hidden):
        """
        Performs a forward pass of the model.

        Args:
            input_text (torch.Tensor): The input text tensor.
            hidden (tuple): The hidden and cell states.

        Returns:
            output (torch.Tensor): The output tensor.
            hidden (tuple): The updated hidden and cell states.

        """
        embedded = self.embedding(input_text)
        embedded = self.dropout(embedded)
        output, hidden = self.lstm(embedded, hidden)
        output = self.fc(output)
        return output, hidden

    def init_hidden(self, batch_size, device):
        """
        Initializes the hidden and cell states.

        Args:
            batch_size (int): The size of the batch.
            device (torch.device): The device to use for the tensors.

        Returns:
            hidden_state (torch.Tensor): The initialized hidden state tensor.
            cell_state (torch.Tensor): The initialized cell state tensor.

        """
        # Adjust hidden and cell states size for bidirectional LSTM
        num_layers = self.num_layers * self.num_directions
        hidden_state = torch.zeros(num_layers, batch_size, self.hidden_size, device=device)
        cell_state = torch.zeros(num_layers, batch_size, self.hidden_size, device=device)
        return hidden_state, cell_state


def train(model, dataloader, optimizer, criterion, epoch, num_epochs):
    """
    Trains the given model using the provided dataloader for a specified number of epochs.

    Args:
        model (torch.nn.Module): The model to be trained.
        dataloader (torch.utils.data.DataLoader): The dataloader containing the training data.
        optimizer (torch.optim.Optimizer): The optimizer used for updating the model's parameters.
        criterion: The loss function used for calculating the loss.
        epoch (int): The current epoch number.
        num_epochs (int): The total number of epochs to train for.

    Returns:
        float: The average loss over all batches in the current epoch.
    """
    model.train()
    total_loss = 0
    total_batches = len(dataloader)
    base_lr = optimizer.param_groups[0]['lr']
    last_lr = 0.0001  # Desired final learning rate
    start_time = time.time()
    for i, (enc_seqs, dec_seqs) in enumerate(dataloader):
        batch_start_time = time.time()

        adjust_learning_rate(optimizer, epoch, i, total_batches, base_lr, last_lr, num_epochs)
        optimizer.zero_grad()
        hidden = model.init_hidden(enc_seqs.size(0))
        output, hidden = model(enc_seqs, hidden)
        print("Output size:", output.size())
        print("Dec seqs size:", dec_seqs.size())
        loss = criterion(output.transpose(1, 2), dec_seqs)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()

        batch_time = time.time() - batch_start_time
        remaining_time = batch_time * (total_batches - i - 1)

        print(f"Training - Epoch: {epoch + 1}, Batch: {i + 1}/{total_batches}, Batch Loss: {loss.item():.4f}, "
              f"LR: {optimizer.param_groups[0]['lr']:.6f}, Time Left: {remaining_time:.2f} sec")
    average_loss = total_loss / total_batches
    total_time = time.time() - start_time
    print(f"Completed Epoch: {epoch + 1}, Total Time: {total_time:.2f} sec")

    return average_loss


def train_CUDA_enabled(model, dataloader, optimizer, criterion, epoch, num_epochs, device='cuda'):
    """
    Trains the model using CUDA-enabled GPU.

    Args:
        model (torch.nn.Module): The model to be trained.
        dataloader (torch.utils.data.DataLoader): The data loader for training data.
        optimizer (torch.optim.Optimizer): The optimizer for updating model parameters.
        criterion (torch.nn.Module): The loss function.
        epoch (int): The current epoch number.
        num_epochs (int): The total number of epochs.
        device (str, optional): The device to be used for training. Defaults to 'cuda'.

    Returns:
        float: The average loss over all batches in the epoch.
    """
    model.train()
    model.to(device)  # Ensure the model is on the correct device
    scaler = torch.cuda.amp.GradScaler()  # Initialize the gradient scaler for mixed precision

    total_loss = 0
    total_batches = len(dataloader)
    base_lr = optimizer.param_groups[0]['lr']
    last_lr = 0.0001  # Desired final learning rate
    start_time = time.time()
    for i, (enc_seqs, dec_seqs) in enumerate(dataloader):
        batch_start_time = time.time()  # Time each batch

        adjust_learning_rate(optimizer, epoch, i, total_batches, base_lr, last_lr, num_epochs)

        # Transfer data to the appropriate device
        enc_seqs, dec_seqs = enc_seqs.to(device), dec_seqs.to(device)

        optimizer.zero_grad()

        with torch.cuda.amp.autocast():  # Enable automatic mixed precision
            hidden = model.init_hidden(enc_seqs.size(0)).to(device)
            output, hidden = model(enc_seqs, hidden)
            loss = criterion(output.transpose(1, 2), dec_seqs)

        # Scale loss and call backward() to create scaled gradients
        scaler.scale(loss).backward()

        # Update the weights
        scaler.step(optimizer)
        scaler.update()

        total_loss += loss.item()
        batch_time = time.time() - batch_start_time
        remaining_time = batch_time * (total_batches - i - 1)
        print(f"Training - Epoch: {epoch + 1}, Batch: {i + 1}/{total_batches}, Batch Loss: {loss.item():.4f}, "
              f"LR: {optimizer.param_groups[0]['lr']:.6f}, Time Left: {remaining_time:.2f} sec")

    average_loss = total_loss / total_batches
    total_time = time.time() - start_time
    print(f"Completed Epoch: {epoch + 1}, Total Time: {total_time:.2f} sec")

    return average_loss


def validate(model, dataloader, criterion, epoch):
    """
    Perform validation on the given model using the provided dataloader and criterion.

    Args:
        model (torch.nn.Module): The model to be validated.
        dataloader (torch.utils.data.DataLoader): The dataloader containing the validation data.
        criterion (torch.nn.Module): The loss criterion used for validation.
        epoch (int): The current epoch number.

    Returns:
        float: The average loss over the validation data.
    """
    model.eval()
    total_loss = 0
    total_batches = len(dataloader)
    start_time = time.time()

    with torch.no_grad():
        for i, (enc_seqs, dec_seqs) in enumerate(dataloader):
            batch_start_time = time.time()
            hidden = model.init_hidden(enc_seqs.size(0))
            output, hidden = model(enc_seqs, hidden)
            loss = criterion(output.transpose(1, 2), dec_seqs)
            total_loss += loss.item()
            batch_time = time.time() - batch_start_time
            remaining_time = batch_time * (total_batches - i - 1)
            print(
                f'Validation - Epoch: {epoch + 1}, Batch: {i + 1}/{total_batches}, Batch Loss: {loss.item():.4f}, '
                f'Time Left: {remaining_time:.2f} sec')
    average_loss = total_loss / total_batches
    total_time = time.time() - start_time
    print(f"Completed Validation: {epoch + 1}, Total Time: {total_time:.2f} sec")

    return average_loss


def main():
    """
    This is the main function that runs the training and validation loop for the SmallRNN model.

    It performs the following steps:
    1. Sets the device to CUDA if available, otherwise sets it to CPU.
    2. Prints the device being used.
    3. Sets the hyperparameters for the model.
    4. Loads the encrypted and decrypted text data.
    5. Creates a dataset and splits it into training and validation sets.
    6. Creates data loaders for the training and validation sets.
    7. Defines the model architecture and moves it to the device.
    8. Defines the loss function, optimizer, and learning rate scheduler.
    9. Trains the model for the specified number of epochs.
    10. Saves the trained model.

    Returns:
    None
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    batch_size = 2000
    hidden_size = 256
    dropout_p = 0.2
    learning_rate = 0.02
    sequence_length = 75
    num_epochs = 2
    num_hidden_layers = 2

    enc_text, dec_text = load_data("../Datasets/Hitchhikers Guide to the Galaxy_encrypted_KEY_newkey.txt",
                                   "../Datasets/Hitchhikers Guide to the Galaxy_decrypted.txt")
    dataset = TextDataset(enc_text, dec_text, sequence_length)
    train_size = int(0.8 * len(dataset))
    val_size = len(dataset) - train_size
    train_dataset, val_dataset = random_split(dataset, [train_size, val_size])

    train_dataloader = DataLoader(train_dataset, batch_size=batch_size, collate_fn=collate_fn_RNN, num_workers=3)
    val_dataloader = DataLoader(val_dataset, batch_size=batch_size, collate_fn=collate_fn_RNN, num_workers=3)

    input_size = output_size = len(set(enc_text))
    model = SmallRNN(input_size, hidden_size, output_size, dropout_p, num_hidden_layers)
    model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, 'min', patience=1, factor=0.1)

    for epoch in range(num_epochs):
        if device == "cuda":
            train_loss = train_CUDA_enabled(model, train_dataloader, optimizer, criterion, epoch, num_epochs)
        else:
            train_loss = train(model, train_dataloader, optimizer, criterion, epoch, num_epochs)
        val_loss = validate(model, val_dataloader, criterion, epoch)
        scheduler.step(val_loss)
        print(f'Epoch {epoch + 1}, Average Train Loss: {train_loss:.4f}, Average Validation Loss: {val_loss:.4f}')
    torch.save(model.state_dict(), '../Enigma_weights_and_loss_plots/Batch50-HidS512-Dr0.2-LR0.002-Ep4-NHL6.pt')


if __name__ == '__main__':
    main()
