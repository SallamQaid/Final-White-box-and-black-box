import java.io.*;
import java.sql.*;
import java.util.*;

public class VulnerableApp {

    // Hardcoded credentials (ثغرة: استخدام بيانات اعتماد في الكود)
    private static final String DB_URL = "jdbc:mysql://localhost:3306/testdb";
    private static final String DB_USER = "root";
    private static final String DB_PASSWORD = "password";

    public static void main(String[] args) {
        // ثغرة: عدم التحقق من المدخلات
        Scanner scanner = new Scanner(System.in);

        System.out.println("Enter your username:");
        String username = scanner.nextLine();

        System.out.println("Enter your password:");
        String password = scanner.nextLine();

        // ثغرة: استعلام SQL عرضة للهجوم بحقن SQL
        authenticateUser(username, password);

        System.out.println("Enter a file path to read:");
        String filePath = scanner.nextLine();

        // ثغرة: تسرب الموارد وإمكانية تنفيذ أوامر نظام خطيرة
        readFile(filePath);

        System.out.println("Enter a command to execute:");
        String command = scanner.nextLine();

        // ثغرة: تنفيذ أوامر النظام بدون التحقق
        executeCommand(command);

        // ثغرة: مشاركة كائن غير آمن بين عدة خيوط
        List<Integer> sharedList = new ArrayList<>();
        for (int i = 0; i < 5; i++) {
            new Thread(new UnsafeThread(sharedList)).start();
        }

        // ثغرة: كلمات مرور مخزنة بشكل غير آمن
        savePassword(password);
    }

    private static void authenticateUser(String username, String password) {
        try (Connection connection = DriverManager.getConnection(DB_URL, DB_USER, DB_PASSWORD);
             Statement stmt = connection.createStatement()) {

            String query = "SELECT * FROM users WHERE username = '" + username +
                    "' AND password = '" + password + "'";

            ResultSet rs = stmt.executeQuery(query);

            if (rs.next()) {
                System.out.println("Authentication successful!");
            } else {
                System.out.println("Authentication failed!");
            }

        } catch (SQLException e) {
            e.printStackTrace();
        }
    }

    private static void readFile(String filePath) {
        try (BufferedReader reader = new BufferedReader(new FileReader(filePath))) {
            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println(line);
            }
        } catch (IOException e) {
            System.out.println("Error reading file: " + e.getMessage());
        }
    }

    private static void executeCommand(String command) {
        try {
            Process process = Runtime.getRuntime().exec(command);
            process.waitFor();
            BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()));

            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println(line);
            }
        } catch (IOException | InterruptedException e) {
            System.out.println("Error executing command: " + e.getMessage());
        }
    }

    private static void savePassword(String password) {
        try (FileWriter writer = new FileWriter("passwords.txt", true)) {
            writer.write(password + "\n"); // ثغرة: حفظ كلمات المرور في نصوص عادية
        } catch (IOException e) {
            System.out.println("Error saving password: " + e.getMessage());
        }
    }

    static class UnsafeThread implements Runnable {
        private final List<Integer> sharedList;

        public UnsafeThread(List<Integer> sharedList) {
            this.sharedList = sharedList;
        }

        @Override
        public void run() {
            for (int i = 0; i < 5; i++) {
                sharedList.add(i); // ثغرة: قد يؤدي إلى مشكلات تزامن
                System.out.println("Added " + i + " to the shared list.");
            }
        }
    }
}
