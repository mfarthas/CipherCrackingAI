package team11;

public class Parameters {

    private final String param1;
    private final String param2;
    private final String param4;
    private final String txt;

    Parameters(String param1, String param2, String param4, String txt){
        this.param1 = param1;
        this.param2 = param2;
        this.param4 = param4;
        this.txt = txt;
    }

    public String toJson(){
        return("{\"param1\": \"" + param1 + "\", \"param2\": \"" + param2 + "\", \"param4\": \"" + param4 + "\", \"txt\": \"" + txt +"\"}");
    }




}
