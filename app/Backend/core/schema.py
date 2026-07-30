from .config import DataBaseConfig


def init_db() -> None:
    try:
        with DataBaseConfig.get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL UNIQUE,
                    hashed_password VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            cur.execute("""
                CREATE TABLE IF NOT EXISTS borrower (
                    loan_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    loan_amount REAL NOT NULL,              -- Сумма займа
                    interest_rate REAL NOT NULL,            -- Процентная ставка
                    total_repayment REAL NOT NULL,          -- Итого к возврату с %
                    status TEXT DEFAULT 'pending',          -- Статус: pending, approved, rejected, paid
                    payment_date TIMESTAMP,                 -- Дата платежа
                    loan_expiration TIMESTAMP,              -- Дата окончания кредита
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE
                )
            """)
            conn.commit()
            print("Database initialized successfully")
    except Exception as e:
        print(f"Catching error while initializing database: {str(e)}")