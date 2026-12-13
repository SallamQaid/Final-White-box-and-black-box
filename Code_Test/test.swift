import Foundation
import Vapor

let app = Application(.development)

// ثغرة XSS
app.get("welcome") { req -> String in
    let user = req.query["user"] ?? "Guest"
    return "<h1>Welcome, \(user)</h1>"
}

// ثغرة Command Injection
app.post("execute") { req -> String in
    let command = try req.content.get(String.self, at: "command")
    let result = shell(command: command) // تنفيذ الأوامر دون تحقق
    return "Command Output: \(result)"
}

// ثغرة Directory Traversal
app.get("read-file") { req -> String in
    let filePath = req.query["filePath"] ?? ""
    do {
        let content = try String(contentsOfFile: filePath)
        return "<pre>\(content)</pre>"
    } catch {
        return "Error reading file: \(error.localizedDescription)"
    }
}

// ثغرة ضعف التحقق عند رفع الملفات
app.post("upload") { req -> String in
    let file = try req.content.decode(FileUpload.self)
    let savePath = "/tmp/uploads/\(file.filename)" // الحفظ مباشرة
    try file.data.write(to: URL(fileURLWithPath: savePath))
    return "File uploaded successfully to \(savePath)"
}

app.run()

// Helper functions and models
struct FileUpload: Content {
    var filename: String
    var data: Data
}

func shell(command: String) -> String {
    let process = Process()
    process.launchPath = "/bin/bash"
    process.arguments = ["-c", command]
    let pipe = Pipe()
    process.standardOutput = pipe
    process.launch()
    let data = pipe.fileHandleForReading.readDataToEndOfFile()
    return String(data: data, encoding: .utf8) ?? "Error executing command"
}
