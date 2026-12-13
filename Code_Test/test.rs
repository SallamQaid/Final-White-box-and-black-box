use std::fs;
use std::io::{self, Write};
use std::process::Command;

fn main() {
    println!("Welcome to Vulnerable Rust App!");
    println!("1. Execute Command");
    println!("2. Read File");
    println!("3. Exit");
    print!("Choose an option: ");
    io::stdout().flush().unwrap();

    let mut choice = String::new();
    io::stdin().read_line(&mut choice).unwrap();
    let choice = choice.trim();

    match choice {
        "1" => execute_command(),
        "2" => read_file(),
        "3" => println!("Goodbye!"),
        _ => println!("Invalid choice!"),
    }
}

fn execute_command() {
    println!("Enter the command to execute: ");
    let mut command = String::new();
    io::stdin().read_line(&mut command).unwrap();
    let command = command.trim();

    // ثغرة Command Injection
    match Command::new("sh").arg("-c").arg(command).output() {
        Ok(output) => {
            println!("Command output:\n{}", String::from_utf8_lossy(&output.stdout));
        }
        Err(e) => {
            println!("Error executing command: {}", e);
        }
    }
}

fn read_file() {
    println!("Enter the file path: ");
    let mut file_path = String::new();
    io::stdin().read_line(&mut file_path).unwrap();
    let file_path = file_path.trim();

    // ثغرة Directory Traversal
    match fs::read_to_string(file_path) {
        Ok(content) => println!("File content:\n{}", content),
        Err(e) => println!("Error reading file: {}", e),
    }
}

// ثغرة تخصيص الذاكرة بدون تحقق
fn unsafe_memory_allocation() {
    use std::ptr;

    unsafe {
        let ptr = ptr::null_mut::<i32>();
        if !ptr.is_null() {
            *ptr = 42; // الوصول إلى ذاكرة غير صالحة
        }
    }
}
