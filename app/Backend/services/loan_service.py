from ..departments.hr import HRAgent
from ..departments.law import LawAgent
from ..departments.finance import FinanceAgent
from ..departments.production import ProductionAgent
from ..schemas.loan_schema import LoanSchemaRequest, LoanSchemaResponse


class LoanService:
    @staticmethod
    def ai_agent(loan_data: LoanSchemaRequest) -> dict:
        "LLM"
        ai_decision = ...

    @staticmethod
    def pipeline_all_departments(user_id: str, user_data: LoanSchemaRequest):
        hr_result = HRAgent.evaluate(
            income=user_data.income,
            employment=user_data.employment
        )

        law_result = LawAgent.evaluate(
            IIN=user_data.IIN,
            full_name=user_data.full_name
        )

        finance_result = FinanceAgent.evaluate(
            income=user_data.income,
            amount=user_data.loan_amount,
            term_months=user_data.term_months
        )

        results = [hr_result, law_result, finance_result]
        reasons = [res["Status"] for res in results if res["Status"] == "REJECTED"]
        if reasons:
            return {
                "Status": "REJECTED",
                "Reason": reasons
            }

        if any(res["Status"] == "PENDING" for res in results):
            return {
                "Status": "PENDING",
                "Reason": "Application forwarded to employee for manual review"
            }


            ai_assessment = cls.ai_agent(user_data)

            return {
                "status": "APPROVED",
                "ai_assessment": ai_assessment,
                "finance_details": finance_result
            }