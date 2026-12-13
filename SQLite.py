# import sqlite3

# def check_tables():
#     conn = sqlite3.connect('users_database.db')
#     cursor = conn.cursor()
    
#     # استعلام لعرض جميع الجداول
#     cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
#     tables = cursor.fetchall()
    
#     conn.close()
#     return tables

# # استدعاء الدالة
# tables = check_tables()
# print("Tables in the database:", tables)




import sqlite3

def inspect_database(db_path):
    try:
        # الاتصال بقاعدة البيانات
        connection = sqlite3.connect(db_path)
        cursor = connection.cursor()

        print("### تفقد قاعدة البيانات ###")

        # استعراض الجداول في قاعدة البيانات
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()

        if not tables:
            print("لا توجد جداول في قاعدة البيانات.")
            return

        for table in tables:
            table_name = table[0]
            print(f"\n### جدول: {table_name} ###")

            # استعراض أعمدة الجدول
            cursor.execute(f"PRAGMA table_info('{table_name}');")
            columns = cursor.fetchall()

            print("الأعمدة:")
            for column in columns:
                print(f"- {column[1]} ({column[2]})")

            # استعراض البيانات في الجدول
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 5;")
            rows = cursor.fetchall()

            if rows:
                print("بيانات (أول 5 سجلات):")
                for row in rows:
                    print(row)
            else:
                print("لا توجد بيانات في هذا الجدول.")

    except sqlite3.Error as e:
        print(f"حدث خطأ أثناء العمل مع قاعدة البيانات: {e}")
    finally:
        # إغلاق الاتصال بقاعدة البيانات
        if connection:
            connection.close()

# استدعاء الدالة
db_path = "اسم_قاعدة_البيانات.db"  # استبدل باسم ملف قاعدة البيانات
inspect_database(db_path)
