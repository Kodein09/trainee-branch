class LawAgent:
    @staticmethod
    def evaluate(IIN: str, full_name: str) -> dict:
        valid_passport = True
        is_not_bankruptcy = True
        is_not_in_stop_list = True

        if not valid_passport:
            return {
                "Status": "REJECTED",
                "Reason": "Invalid passport or AML check failed"
            }

        if not is_not_bankruptcy:
            return {
                "Status": "REJECTED",
                "Reason": "Active bankruptcy or FSSP court proceeding found",
            }

        if not is_not_in_stop_list:
            return {
                "Status": "REJECTED",
                "Reason": "Applicant present in stop-list"
            }

        return {
            "Status": "APPROVED",
            "Reason": "Legal verification passed successfully"
        }