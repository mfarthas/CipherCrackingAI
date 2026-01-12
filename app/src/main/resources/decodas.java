import javafx.event.ActionEvent;
import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.fxml.Initializable;
import javafx.geometry.Insets;
import javafx.scene.Node;
import javafx.scene.Parent;
import javafx.scene.Scene;
import javafx.scene.control.Button;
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

import java.io.IOException;
import java.net.URL;
import java.util.Objects;
import java.util.ResourceBundle;


import java.util.logging.Level;
import java.util.logging.Logger;

import jep.Jep;
import jep.JepException;
import jep.SharedInterpreter;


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


    public void decodeButtonAction(ActionEvent event) throws IOException{
        
        //get text input
        String textParam1 = param1.getText();
        String textParam2 = param2.getText();
        String textParam4 = param4.getText();
        String decryptStr = decryptInput.getText();
        
        System.out.println(textParam1 + " " + textParam2 + " " + textParam4 + " " + decryptStr); //test to see if we get the text from our text fields


        //send text input to txt





        //run RNN python code make sure to add a file reading so it can get our input param
        
        Jep jep;
    
        try {
                jep = new SharedInterpreter();
                jep.runScript("src/main/python/test.py");
                jep.close();
        }catch(JepException e){
            System.out.println("smth fucked up" + e);;
        }

        //here we are going to update the gui


    }


    @Override
    public void initialize(URL url, ResourceBundle rb) {
        //Stop(background);
    }
    /* Ignore this is just colour change
    static void Stop(Pane pane) {
        Stop[] stops = new Stop[] {new Stop(0, Color.BURLYWOOD), new Stop(1, Color.BROWN)};
        LinearGradient lgcolor = new LinearGradient(0, 0, 1, 0, true, CycleMethod.NO_CYCLE, stops);
        BackgroundFill bgfill = new BackgroundFill(lgcolor, CornerRadii.EMPTY, Insets.EMPTY);
        background.setBackground(new Background(bgfill));
    }
    */
}