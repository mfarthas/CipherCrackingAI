package team11;
import java.net.URI;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.http.HttpClient;
import java.io.IOException;


public class ApiClient {

    public static String sendDecryption(String param1, String param2, String param4, String txt) throws IOException, InterruptedException{

        Parameters p = new Parameters(param1, param2, param4, txt);
        System.out.println(p.toJson());

        String url = "http://127.0.0.1:5000/decrypt";
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create(url))
                .POST(HttpRequest.BodyPublishers.ofString(p.toJson()))
                .header("Content-Type", "application/json")
                .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());

        System.out.println(response.body());
        return response.body();
    }
}
