import sqlite3
import os
import subprocess

# 1. استخدام إدخال المستخدم المباشر لإنشاء استعلامات SQL (ثغرة SQL Injection)
def get_user_data(user_id):
    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()
    # ثغرة: دمج الإدخال مباشرة مع استعلام SQL
    query = f"SELECT * FROM users WHERE id = {user_id};"
    cursor.execute(query)
    data = cursor.fetchall()
    conn.close()
    return data

# 2. تنفيذ أوامر النظام باستخدام إدخال المستخدم (ثغرة Command Injection)
def execute_command(command):
    # ثغرة: تنفيذ إدخال المستخدم مباشرة كأمر نظام
    subprocess.run(command, shell=True)

# 3. تحميل ملفات غير آمنة بناءً على إدخال المستخدم (ثغرة File Inclusion)
def read_file(file_path):
    # ثغرة: السماح بإدخال المسار مباشرة
    with open(file_path, "r") as file:
        return file.read()

# 4. تخزين كلمات مرور غير مشفرة (ثغرة عدم التشفير)
def store_password(username, password):
    with open("passwords.txt", "a") as file:
        # ثغرة: تخزين كلمات المرور كنصوص عادية
        file.write(f"{username}:{password}\n")

# 5. استخدام مكتبات بدون التحقق من المصادر (ثغرة Supply Chain Attack)
def import_untrusted_module(module_name):
    # ثغرة: استيراد مكتبة بناءً على إدخال المستخدم
    module = __import__(module_name)
    return module

# أمثلة توضيحية لاستخدام الكود
if __name__ == "__main__":
    # ثغرة SQL Injection
    user_input = input("Enter user ID: ")
    print(get_user_data(user_input))

    # ثغرة Command Injection
    command = input("Enter command to execute: ")
    execute_command(command)

    # ثغرة File Inclusion
    file_name = input("Enter file name to read: ")
    print(read_file(file_name))

    # تخزين كلمة مرور غير مشفرة
    username = input("Enter username: ")
    password = input("Enter password: ")
    store_password(username, password)

    # استيراد مكتبة بناءً على إدخال المستخدم
    module_name = input("Enter module name to import: ")
    module = import_untrusted_module(module_name)
    print(f"Imported module: {module}")
