package main

import (
	"bufio"
	"fmt"
	"net/http"
	"os"
	"os/exec"
	"strings"
)

func main() {
	fmt.Println("Welcome to Vulnerable Go App!")
	fmt.Println("1. Execute Command")
	fmt.Println("2. Read File")
	fmt.Println("3. Start HTTP Server")
	fmt.Println("4. Exit")
	fmt.Print("Choose an option: ")

	var choice int
	fmt.Scan(&choice)

	switch choice {
	case 1:
		executeCommand()
	case 2:
		readFile()
	case 3:
		startHTTPServer()
	case 4:
		fmt.Println("Goodbye!")
	default:
		fmt.Println("Invalid choice!")
	}
}

func executeCommand() {
	fmt.Print("Enter the command to execute: ")
	reader := bufio.NewReader(os.Stdin)
	command, _ := reader.ReadString('\n')
	command = strings.TrimSpace(command)

	// ثغرة Command Injection
	out, err := exec.Command("sh", "-c", command).Output()
	if err != nil {
		fmt.Printf("Error executing command: %v\n", err)
		return
	}
	fmt.Printf("Command output:\n%s\n", out)
}

func readFile() {
	fmt.Print("Enter file path: ")
	reader := bufio.NewReader(os.Stdin)
	filePath, _ := reader.ReadString('\n')
	filePath = strings.TrimSpace(filePath)

	// ثغرة Directory Traversal
	content, err := os.ReadFile(filePath)
	if err != nil {
		fmt.Printf("Error reading file: %v\n", err)
		return
	}
	fmt.Printf("File Content:\n%s\n", content)
}

func startHTTPServer() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		// ثغرة XSS
		query := r.URL.Query().Get("name")
		fmt.Fprintf(w, "Hello, %s!", query)
	})

	// ثغرة Server Misconfiguration (ضعف التهيئة)
	fmt.Println("Starting HTTP server on port 8080...")
	err := http.ListenAndServe(":8080", nil)
	if err != nil {
		fmt.Printf("Error starting server: %v\n", err)
	}
}
