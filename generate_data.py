import mysql.connector
from faker import Faker
import random

fake = Faker()

def get_db_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="rootpassword",
        database="sourcedb"
    )

def generate_users(cursor, num=1000):
    print(f"Đang tạo {num} Users...")
    sql = "INSERT INTO users (username, email, full_name, status) VALUES (%s, %s, %s, %s)"
    values = [(fake.unique.user_name(), fake.unique.email(), fake.name(), random.choice(['active', 'inactive', 'suspended'])) for _ in range(num)]
    cursor.executemany(sql, values)

def generate_tags(cursor, num=100):
    print(f"Đang tạo {num} Tags...")
    sql = "INSERT INTO tags (name, post_count) VALUES (%s, %s)"
    # Thêm str(i) để đảm bảo name là unique (tránh lỗi trùng lặp từ Faker)
    values = [(fake.unique.word() + str(i), 0) for i in range(num)]
    cursor.executemany(sql, values)

def generate_posts(cursor, num=5000, num_users=1000):
    print(f"Đang tạo {num} Posts...")
    sql = "INSERT INTO posts (user_id, title, content, status, view_count) VALUES (%s, %s, %s, %s, %s)"
    values = [(random.randint(1, num_users), fake.sentence(), fake.text(), random.choice(['draft', 'published', 'archived']), random.randint(0, 1000)) for _ in range(num)]
    cursor.executemany(sql, values)

def generate_comments(cursor, num=10000, num_users=1000, num_posts=5000):
    print(f"Đang tạo {num} Comments...")
    sql = "INSERT INTO comments (post_id, user_id, content) VALUES (%s, %s, %s)"
    values = [(random.randint(1, num_posts), random.randint(1, num_users), fake.text()) for _ in range(num)]
    cursor.executemany(sql, values)

if __name__ == "__main__":
    db = get_db_connection()
    cursor = db.cursor()
    
    # Thực thi các hàm sinh dữ liệu
    generate_users(cursor, 1000)
    generate_tags(cursor, 100)
    generate_posts(cursor, 5000)
    generate_comments(cursor, 10000)
    
    db.commit()
    cursor.close()
    db.close()
    print("Đã đổ dữ liệu mẫu vào MySQL thành công!")