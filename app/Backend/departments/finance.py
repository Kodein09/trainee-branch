class FinanceAgent:
    @staticmethod
    def evaluate(income: float, amount: float, term_months: int) -> dict:
        if income <= 0:
            return {
                "Status": "REJECTED",
                "DLI": 0.0,
                "Interest rate": 0.0,
                "reason": "Incorrect income or term"
            }

        monthly_payment = amount / term_months
        debt_load_indicator = monthly_payment / income
        interest_rate = 14.0
        if debt_load_indicator > 0.3:
            interest_rate = 22.5

        if debt_load_indicator > 0.5:
            return {
                "Status": "REJECTED",
                "Interest rate": interest_rate,
                "DLI": round(debt_load_indicator, 2),
                "Reason": "High DLI, (above 50%)"
            }
        elif 0.3 <= debt_load_indicator <= 0.5:
            return {
                "status": "PENDING",
                "interest_rate": interest_rate,
                "dli": round(debt_load_indicator, 2),
                "reason": "DLI in grey zone (30-50%). Forwarded to human officer"
            }
        else:
            return {
                "Status": "APPROVED",
                "Interest rate": interest_rate,
                "DLI": round(debt_load_indicator, 2),
                "Reason": "Low DLI (below 30%)"
            }