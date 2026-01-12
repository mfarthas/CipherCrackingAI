from flask import Flask, jsonify, request

from RNN.Run_Small_RNN import main

app = Flask(__name__)


# Route to obtain a decryption
@app.route('/decrypt', methods=['POST'])
def decrypt():
    body = request.get_json()
    print(body)

    decr, hidden = main(input_size_=body["param1"], hidden_size_=body["param2"], num_layers_=body["param4"],
                        input_text=body["txt"])

    response = {
        "statusCode": 201,
        "status": "success",
        "message": "",
        "data": {
            "decryption": decr,
            "hiddenSize": hidden
        }
    }

    return jsonify(response)


if __name__ == '__main__':
    app.run(debug=True)
