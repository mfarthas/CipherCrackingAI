package team11;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.JsonNode;

import java.io.IOException;


public class ReturnBody {

    private int statusCode;
    private String status;
    private String message;
    private String decryption;
    private int hiddenSize;

    public ReturnBody(int statusCode, String status, String message, String decryption, int hiddenSize) {
        this.statusCode = statusCode;
        this.status = status;
        this.message = message;
        this.decryption = decryption;
        this.hiddenSize = hiddenSize;
    }

    public ReturnBody(){
        this.statusCode = 500;
        this.status = "Internal Server Error";
        this.message = "Empty body, no body received.";
        this.decryption = "";
    }

    public ReturnBody(String body) throws IOException {

        // Create ObjectMapper instance
        ObjectMapper objectMapper = new ObjectMapper();

        // Parse JSON string to JsonNode
        JsonNode bodyObject = objectMapper.readTree(body);

        this.statusCode = bodyObject.get("statusCode").asInt();
        this.status = bodyObject.get("status").asText();
        this.message = bodyObject.get("message").asText();

        if(this.statusCode == 200 || this.statusCode == 201) {
            this.decryption = bodyObject.get("data").get("decryption").textValue();
            this.hiddenSize = bodyObject.get("data").get("hiddenSize").intValue();
        }
        else{
            this.decryption = "";
            this.hiddenSize = -1;
        }
    }

    /**
     * Updtaes the whole object with the provided json string
     * @param body
     * @throws IOException
     */
    public void updateBody(String body) throws IOException {
        // Create ObjectMapper instance
        ObjectMapper objectMapper = new ObjectMapper();

        // Parse JSON string to JsonNode
        JsonNode bodyObject = objectMapper.readTree(body);

        this.statusCode = bodyObject.get("statusCode").asInt();
        this.status = bodyObject.get("status").asText();
        this.message = bodyObject.get("message").asText();

        if(this.statusCode == 200 || this.statusCode == 201) {
            this.decryption = bodyObject.get("data").get("decryption").textValue();
            this.hiddenSize = bodyObject.get("data").get("hiddenSize").intValue();
        }
        else{
            this.decryption = "";
            this.hiddenSize = -1;
        }
    }

    public String getDecryption(){
        return this.decryption;
    }

    public int getHiddenSize() {
        return hiddenSize;
    }

    public int getStatusCode() {
        return statusCode;
    }

    public String getStatus() {
        return status;
    }

    public String getMessage() {
        return message;
    }

    @Override
    public String toString() {
        return "ReturnBody{" +
                "statusCode=" + statusCode +
                ", status='" + status + '\'' +
                ", message='" + message + '\'' +
                ", decryption='" + decryption + '\'' +
                ", hiddenSize=" + hiddenSize +
                '}';
    }
}
