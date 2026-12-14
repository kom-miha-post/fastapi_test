from fastapi import *
from pydantic import *

app = FastAPI()
BALANCE = {}

class OperationRequest(BaseModel):
    wallet_name: str
    amount: float
    description: str | None = None

@app.post("/wallets/{name}")
def create_wallet(name: str, initial_balance: float = 0):
    if name in BALANCE:
        raise HTTPException(
            status_code=404,
            detail=f"Wallet '{name}' already exists"
        )
    BALANCE[name] = initial_balance
    return {
        "message": f"Wallet '{name}' created",
        "wallet": name,
        "balance": BALANCE[name]
    }

@app.post("/operations/income")
def add_income(opeartion: OperationRequest):
    if opeartion.wallet_name not in BALANCE:
        raise HTTPException(
            status_code=404,
            detail=f"wallet '{opeartion.wallet_name}' not found"
        )
    if opeartion.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="amount must be positive"
        )
    BALANCE[opeartion.wallet_name] += opeartion.amount
    return{
        "message": "Income added",
        "wallet": opeartion.wallet_name,
        "amount": opeartion.amount,
        "description": opeartion.description,
        "balance": BALANCE[opeartion.wallet_name]
    }

@app.post("/operations/expense")
def add_expense(operation: OperationRequest):
    if operation.wallet_name not in BALANCE:
            raise HTTPException(
                status_code=404,
                detail=f"wallet '{operation.wallet_name}' not found"
            )
    if operation.amount <= 0:
        raise HTTPException(
            status_code=400,
            detail="amount must be positive"
        )
    if BALANCE[operation.wallet_name] < operation.amount:
        raise HTTPException(
            status_code=400,
            detail=f"Insuffosient funds. Available: {BALANCE[operation.wallet_name]}"
        )
    BALANCE[operation.wallet_name] -= operation.amount
    return{
        "message": "Expense added",
        "wallet": operation.wallet_name,
        "amount": operation.amount,
        "description": operation.description,
        "balance": BALANCE[operation.wallet_name]
    }