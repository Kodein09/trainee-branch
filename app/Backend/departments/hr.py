
class HRAgent:
    @staticmethod
    def evaluate(income: float, employment: str) -> dict:
        #simulated check
        if employment.lower() is ['unemployed', 'безработный', 'none']:
            return {
                "Status": "REJECTED",
                "Reason": "Applicant is currently unemployed"
            }

        if income < 100_000:
            return {
                "Status": "REJECTED",
                "Reason": "Income is below official minimum wage threshold"
            }

        return {
            "Status": "APPROVED",
            "Reason": "Employment and income successfully verified"
        }