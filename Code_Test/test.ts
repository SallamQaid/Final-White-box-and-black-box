import express from "express";
import fs from "fs";
import { exec } from "child_process";

const app = express();
app.use(express.urlencoded({ extended: true }));

// ثغرة XSS
app.get("/", (req, res) => {
  const user = req.query.user as string || "Guest";
  res.send(`<h1>Welcome, ${user}</h1>`);
});

// ثغرة Command Injection
app.post("/execute", (req, res) => {
  const command = req.body.command as string;
  exec(command, (err, stdout, stderr) => {
    if (err) {
      res.status(500).send(`Error: ${stderr}`);
    } else {
      res.send(`Output: ${stdout}`);
    }
  });
});

// ثغرة Directory Traversal
app.get("/read-file", (req, res) => {
  const filePath = req.query.filePath as string;
  fs.readFile(filePath, "utf8", (err, data) => {
    if (err) {
      res.status(500).send("Error reading file");
    } else {
      res.send(`<pre>${data}</pre>`);
    }
  });
});

// ثغرة ضعف التهيئة
app.listen(3000, () => {
  console.log("Server is running on http://localhost:3000");
});
