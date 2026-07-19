from pydantic import BaseModel

class SaleCreate(BaseModel):
    user_id: int
    brand_id: int
    earning: float
    
class WithdrawRequest(BaseModel):
    user_id: int
    amount: float
    