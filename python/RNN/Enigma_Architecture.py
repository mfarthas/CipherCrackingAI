import torch
import torch.nn as nn


class EnigmaRNN(nn.Module):
    """
    A recurrent neural network model for the Enigma architecture.

    Args:
        input_size (int): The size of the input vocabulary.
        hidden_size (int): The size of the hidden state.
        output_size (int): The size of the output vocabulary.
        dropout_p (float): The probability of dropout.
        num_layers (int): The number of recurrent layers.
        bidirectional (bool, optional): If True, the LSTM layers are bidirectional. Default is False.

    Attributes:
        bidirectional (bool): If True, the LSTM layers are bidirectional.
        hidden_size (int): The size of the hidden state.
        num_layers (int): The number of recurrent layers.
        num_directions (int): The number of directions (1 for unidirectional, 2 for bidirectional).
        embedding (nn.Embedding): The embedding layer.
        lstm (nn.LSTM): The LSTM layer.
        batch_norm (nn.BatchNorm1d): The batch normalization layer.
        fc (nn.Linear): The fully connected layer.
        dropout (nn.Dropout): The dropout layer.
        activation (nn.LeakyReLU): The activation function.

    Methods:
        forward(input_text, hidden): Performs a forward pass of the model.
        init_hidden(batch_size, device): Initializes the hidden state and cell state.

    """

    def __init__(self, input_size, hidden_size, output_size, dropout_p, num_layers, bidirectional=False):
        super(EnigmaRNN, self).__init__()
        self.bidirectional = bidirectional
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.num_directions = 2 if bidirectional else 1

        self.embedding = nn.Embedding(input_size, hidden_size)
        self.lstm = nn.LSTM(hidden_size, hidden_size, num_layers=num_layers, batch_first=True,
                            bidirectional=bidirectional)
        self.batch_norm = nn.BatchNorm1d(hidden_size * self.num_directions)
        self.fc = nn.Linear(hidden_size * self.num_directions, output_size)
        self.dropout = nn.Dropout(dropout_p)
        self.activation = nn.LeakyReLU()

    def forward(self, input_text, hidden):
        """
        Performs a forward pass of the model.

        Args:
            input_text (torch.Tensor): The input text tensor.
            hidden (tuple): The hidden state and cell state.

        Returns:
            output (torch.Tensor): The output tensor.
            hidden (tuple): The updated hidden state and cell state.

        """
        embedded = self.embedding(input_text)
        embedded = self.dropout(embedded)
        output, hidden = self.lstm(embedded, hidden)

        batch_size, seq_len, num_features = output.size()
        output = output.contiguous().view(batch_size * seq_len, num_features)
        output = self.batch_norm(output)
        output = output.view(batch_size, seq_len, num_features)

        output = self.fc(output)
        output = self.activation(output)
        return output, hidden

    def init_hidden(self, batch_size, device):
        """
        Initializes the hidden state and cell state.

        Args:
            batch_size (int): The batch size.
            device (torch.device): The device to use for the tensors.

        Returns:
            hidden_state (torch.Tensor): The initialized hidden state.
            cell_state (torch.Tensor): The initialized cell state.

        """
        num_layers = self.num_layers * self.num_directions
        hidden_state = torch.zeros(num_layers, batch_size, self.hidden_size, device=device)
        cell_state = torch.zeros(num_layers, batch_size, self.hidden_size, device=device)
        return hidden_state, cell_state
