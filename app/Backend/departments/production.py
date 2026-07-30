from ..schemas.loan_schema import LoanSchemaResponse
from ..repository.loan_repository import LoanRepository


class ProductionAgent:
    @staticmethod
    def add_application(user_id: str, loan_data: LoanSchemaResponse):
        loan_id = LoanRepository.add_application(
            user_id=user_id,
            loan_amount=loan_data.amount,
            interest_rate=loan_data.interest_rate,
            total_repayment=loan_data.total_repayment,
            status=loan_data.status,
            payment_date=loan_data.payment_date,
            loan_expiration=loan_data.loan_expiration
        )
        return loan_id