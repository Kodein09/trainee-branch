from fastapi import APIRouter, status, Query

from ..schemas.loan_schema import LoanSchemaRequest
from ..services.loan_service import LoanService

router = APIRouter(tags=["Application"])

@router.post('/loan', status_code=status.HTTP_201_CREATED)
def loan(loan_data: LoanSchemaRequest, user_id: str = Query(description="ID authorized user")) -> dict:
    department_result = LoanService.pipeline_all_departments(
        user_id=user_id,
        user_data=loan_data
    )

    return {
        "result": department_result
    }