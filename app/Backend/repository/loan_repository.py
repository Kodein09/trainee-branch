from datetime import datetime

from ..core.schema import DataBaseConfig


class LoanRepository:
    @staticmethod
    def add_application(
        user_id: str,
        loan_amount: float,
        interest_rate: float,
        total_repayment: float,
        status: str,
        payment_date: datetime,
        loan_expiration: datetime
    ) -> str:
        try:
            with DataBaseConfig.get_connection() as conn:
                cur = conn.cursor()
                cur.execute("""
                    INSERT INTO borrower (
                        user_id, loan_amount, interest_rate, total_repayment, status, payment_date, loan_expiration
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (user_id, loan_amount, interest_rate, total_repayment, status, payment_date,
                      loan_expiration,))
                conn.commit()
                return cur.lastrowid
        except Exception as e:
            return f"Catching error while added application: {str(e)}"