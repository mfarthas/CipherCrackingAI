package team11;
import javafx.event.ActionEvent;
import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.fxml.Initializable;
import javafx.geometry.Insets;
import javafx.scene.Node;
import javafx.scene.Parent;
import javafx.scene.Scene;
import javafx.scene.control.Button;
import javafx.scene.control.Label;
import javafx.scene.control.TextField;
import javafx.scene.layout.AnchorPane;
import javafx.scene.layout.Background;
import javafx.scene.layout.BackgroundFill;
import javafx.scene.layout.CornerRadii;
import javafx.scene.layout.Pane;
import javafx.scene.paint.Color;
import javafx.scene.paint.CycleMethod;
import javafx.scene.paint.LinearGradient;
import javafx.scene.paint.Stop;
import javafx.stage.Stage;
import jep.Jep;
import jep.JepException;
import jep.SharedInterpreter;

import java.io.IOException;
import java.net.URL;
import java.util.Objects;
import java.util.ResourceBundle;

public class decodas implements Initializable{
    //@FXML
    //private static Pane background;

    @FXML
    private Button triga;

    @FXML
    private TextField param1;

    @FXML
    private TextField param2;

    @FXML
    private TextField param4;

    @FXML
    private TextField decryptInput;

    @FXML
    private Label decryptOutput;


    public void decodeButtonAction(ActionEvent event) throws IOException{
        
        //get text input
        String textParam1 = param1.getText();
        String textParam2 = param2.getText();
        String textParam4 = param4.getText();
        String decryptStr = decryptInput.getText(); 
        
        System.out.println(textParam1 + " " + textParam2 + " " + textParam4 + " " + decryptStr); //test to see if we get the text from our text fields

        ReturnBody outputBody = new ReturnBody();

        //send text input to the Endpoint

        try {
            String b = ApiClient.sendDecryption(textParam1, textParam2, textParam4, decryptStr);
            System.out.println(b);
            outputBody.updateBody(b);
        } catch (IOException | InterruptedException ex) {
            throw new RuntimeException(ex);
        }


        if(outputBody.getStatusCode() == 201){
            decryptOutput.setText(outputBody.getDecryption());
            System.out.println(outputBody.getDecryption());
        }
        else{
            decryptOutput.setText("An error has occured, please check the console.");
            System.out.println("Error");
            System.out.println(outputBody);
        }


    }


    @Override
    public void initialize(URL url, ResourceBundle rb) {
        //Stop(background);
    }
}