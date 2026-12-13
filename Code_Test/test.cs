using System;
using System.Data.SqlClient;
using System.IO;

namespace VulnerableApp
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Welcome to VulnerableApp!");

            Console.WriteLine("1. Login");
            Console.WriteLine("2. Read File");
            Console.WriteLine("3. Exit");
            Console.Write("Choose an option: ");

            string choice = Console.ReadLine();
            switch (choice)
            {
                case "1":
                    Login();
                    break;
                case "2":
                    ReadFile();
                    break;
                case "3":
                    Console.WriteLine("Goodbye!");
                    break;
                default:
                    Console.WriteLine("Invalid option!");
                    break;
            }
        }

        static void Login()
        {
            Console.Write("Enter username: ");
            string username = Console.ReadLine();
            Console.Write("Enter password: ");
            string password = Console.ReadLine();

            // ثغرة SQL Injection
            string connectionString = "Server=myServer;Database=myDB;User Id=myUser;Password=myPass;";
            string query = $"SELECT * FROM Users WHERE Username = '{username}' AND Password = '{password}'";

            using (SqlConnection connection = new SqlConnection(connectionString))
            {
                try
                {
                    connection.Open();
                    SqlCommand command = new SqlCommand(query, connection);
                    SqlDataReader reader = command.ExecuteReader();

                    if (reader.HasRows)
                    {
                        Console.WriteLine("Login successful!");
                    }
                    else
                    {
                        Console.WriteLine("Invalid credentials.");
                    }
                }
                catch (Exception ex)
                {
                    // تسريب معلومات حساسة
                    Console.WriteLine($"Error: {ex.Message}");
                }
            }
        }

        static void ReadFile()
        {
            Console.Write("Enter the file path: ");
            string filePath = Console.ReadLine();

            try
            {
                // ثغرة Directory Traversal
                string content = File.ReadAllText(filePath);
                Console.WriteLine("File Content:");
                Console.WriteLine(content);
            }
            catch (FileNotFoundException)
            {
                Console.WriteLine("File not found.");
            }
            catch (Exception ex)
            {
                // تسريب معلومات حساسة
                Console.WriteLine($"Error: {ex.Message}");
            }
        }

        static void ProcessData(string input)
        {
            // ثغرة عدم فلترة المدخلات
            Console.WriteLine($"Processing input: {input}");
            ExecuteCommand(input);
        }

        static void ExecuteCommand(string command)
        {
            try
            {
                // ثغرة Command Injection
                System.Diagnostics.Process.Start("cmd.exe", $"/C {command}");
            }
            catch (Exception ex)
            {
                Console.WriteLine($"Error: {ex.Message}");
            }
        }
    }
}
