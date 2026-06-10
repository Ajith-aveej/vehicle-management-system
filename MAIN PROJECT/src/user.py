from src.database import get_connection

class User:

    @staticmethod
    def register_user(name, email):
        conn = get_connection()
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO users (name, email) VALUES (%s,%s)",
                (name, email)
            )
            conn.commit()
            print("✅ User registered successfully")
        except:
            print("⚠️ Email already exists")
        conn.close()

    @staticmethod
    def get_user(email):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cur.fetchone()
        conn.close()
        return user
