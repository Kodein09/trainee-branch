from pydantic import EmailStr

from ..core.config import DataBaseConfig

class UserRepository:
    @staticmethod
    def add_user(name: str, email: EmailStr, hashed_password: str) -> dict:
        with DataBaseConfig.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO users (username, email, hashed_password)
                VALUES (?, ?, ?)
            """, (name, email, hashed_password))
            conn.commit()
            return {
                "user_id": cur.lastrowid,
            }

    @staticmethod
    def get_user_by_email(email: EmailStr) -> dict | None:
        with DataBaseConfig.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
                    SELECT user_id, username, email, hashed_password 
                    FROM users WHERE email = ?
                """, (email,))
            row = cur.fetchone()

            if not row:
                return None

            return {
                "user_id": row[0],
                "username": row[1],
                "email": row[2],
                "hashed_password": row[3]
            }