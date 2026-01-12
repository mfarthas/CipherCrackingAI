import string

import torch

from Small_RNN import SmallRNN


def main(input_size_="26", hidden_size_="128", dropout_p_="0.2", num_layers_="2", input_text=None):
    """
    Run the SmallRNN model to generate predicted output based on user input.

    Args:
        input_size_ (str): The size of the input vocabulary. Default is "26".
        hidden_size_ (str): The size of the hidden layer in the RNN. Default is "128".
        dropout_p_ (str): The probability of dropout. Default is "0.2".
        num_layers_ (str): The number of layers in the RNN. Default is "2".
        input_text (str): The input text to generate predicted output for. Default is None.

    Returns:
        tuple: A tuple containing the predicted output and the hidden size used in the model.
    """
    # Load the model
    input_size = int(input_size_)
    output_size = input_size
    hidden_size = int(hidden_size_)
    dropout_p = float(dropout_p_)
    num_layers = int(num_layers_)
    model = SmallRNN(input_size, hidden_size, output_size, dropout_p, num_layers)
    model.load_state_dict(torch.load('../RNN_Weights/model_KEY_newkey.pt', map_location=torch.device('cpu')))
    model.eval()
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    token_to_idx = {ch: idx for idx, ch in enumerate(string.ascii_lowercase)}
    idx_to_token = {idx: ch for ch, idx in token_to_idx.items()}

    def preprocess_text(text):
        # Convert each character in the input_text text to the corresponding index
        text_idx = [token_to_idx.get(char, 26) for char in text.lower()]  # Use 26 for any out-of-vocab character
        return torch.tensor(text_idx, dtype=torch.long)

    # Function to preprocess user input_text text using the predefined token_to_idx mapping
    def preprocess_input(input_text):
        return preprocess_text(input_text).view(1, -1)  # reshape for batch size of 1

    # Start interactive session
    while True:
        if input_text is None:
            user_input = input("Enter your text (or type 'exit' to quit): ")
            if user_input.lower() == 'exit':
                break
            if len(user_input) == 0:
                print("Please enter some text")
                continue
        else:
            user_input = input_text

        prepared_input = preprocess_input(user_input)
        hidden = model.init_hidden(1, device=device)
        output, _ = model(prepared_input, hidden)

        # Assuming output is logits; convert to probabilities to interpret
        probabilities = torch.softmax(output, dim=-1)
        predicted_idx = torch.argmax(probabilities, dim=-1)
        predicted_char = ''.join(
            [idx_to_token[idx.item()] for idx in predicted_idx[0]])  # correct tensor to int conversion

        print("Predicted output:", predicted_char)

        if input_text is not None:
            return predicted_char, hidden_size


if __name__ == '__main__':
    main()
