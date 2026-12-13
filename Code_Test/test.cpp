#include <iostream>
#include <cstring>
#include <fstream>
#include <cstdlib>

using namespace std;

// دالة تسجيل الدخول
bool login() {
    char username[20];
    char password[20];

    cout << "Enter username: ";
    cin >> username;

    cout << "Enter password: ";
    cin >> password;

    // مقارنة كلمات المرور بشكل غير آمن
    if (strcmp(username, "admin") == 0 && strcmp(password, "password123") == 0) {
        return true;
    } else {
        return false;
    }
}

// إضافة مستخدم جديد
void addUser() {
    char username[20];
    char password[20];

    cout << "Enter new username: ";
    cin >> username;

    cout << "Enter new password: ";
    cin >> password;

    // حفظ بيانات المستخدمين في ملف نصي (غير آمن)
    ofstream file("users.txt", ios::app);
    if (file.is_open()) {
        file << username << " " << password << endl;
        file.close();
    } else {
        cout << "Error opening file!" << endl;
    }
}

// عرض جميع المستخدمين (ثغرة واضحة إذا كان هناك كلمات مرور مخزنة)
void showUsers() {
    ifstream file("users.txt");
    string line;

    if (file.is_open()) {
        while (getline(file, line)) {
            cout << line << endl;
        }
        file.close();
    } else {
        cout << "Error opening file!" << endl;
    }
}

// دالة بها مشكلة استغلال تجاوز حدود المصفوفة
void bufferOverflowExample() {
    char buffer[10];
    cout << "Enter input (max 10 characters): ";
    cin >> buffer; // لا يتم التحقق من طول المدخلات
    cout << "You entered: " << buffer << endl;
}

// توليد رقم عشوائي بدون أمان
void generateRandomNumber() {
    int number = rand(); // توليد رقم عشوائي باستخدام rand (غير آمن)
    cout << "Generated random number: " << number << endl;
}

// وظيفة عرض القائمة الرئيسية
void mainMenu() {
    int choice;
    do {
        cout << "\n1. Login" << endl;
        cout << "2. Add User" << endl;
        cout << "3. Show Users" << endl;
        cout << "4. Buffer Overflow Example" << endl;
        cout << "5. Generate Random Number" << endl;
        cout << "6. Exit" << endl;
        cout << "Enter your choice: ";
        cin >> choice;

        switch (choice) {
            case 1:
                if (login()) {
                    cout << "Login successful!" << endl;
                } else {
                    cout << "Invalid username or password!" << endl;
                }
                break;
            case 2:
                addUser();
                break;
            case 3:
                showUsers();
                break;
            case 4:
                bufferOverflowExample();
                break;
            case 5:
                generateRandomNumber();
                break;
            case 6:
                cout << "Exiting..." << endl;
                break;
            default:
                cout << "Invalid choice!" << endl;
        }
    } while (choice != 6);
}

// الدالة الرئيسية
int main() {
    cout << "Welcome to the insecure application!" << endl;
    mainMenu();
    return 0;
}
