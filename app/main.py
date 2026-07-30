from fastapi import FastAPI

from .Backend.core.schema import init_db
from .Backend.routers.auth import router as auth_router
from .Backend.routers.loans import router as loan_router

app = FastAPI(title="Online Loan Issuance")

app.include_router(auth_router)
app.include_router(loan_router)

@app.on_event("startup")
def startup_event():
    init_db()
