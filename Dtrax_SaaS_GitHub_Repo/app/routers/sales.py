
from fastapi import APIRouter
router = APIRouter(prefix="/sales")

@router.post("/")
def create_sale(amount: float, vatable: bool=True):
    vat = round(amount * 0.075,2) if vatable else 0
    return {"amount": amount, "vat": vat}
