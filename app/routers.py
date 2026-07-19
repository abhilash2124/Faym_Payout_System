from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Sale
from app.schemas import SaleCreate
from app.models import Sale, Payout, User
from datetime import datetime, timedelta

from app.models import Withdrawal
from app.schemas import WithdrawRequest

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
@router.post("/sales")
def create_sale(sale: SaleCreate, db: Session = Depends(get_db)):

    new_sale = Sale(
        user_id=sale.user_id,
        brand_id=sale.brand_id,
        earning=sale.earning
    )

    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)

    return new_sale

@router.post("/advance-payout")
def process_advance_payout(db: Session = Depends(get_db)):
    eligible_sales = db.query(Sale).filter(
        Sale.status == "pending",
        Sale.advance_paid == False
    ).all()

    processed = 0

    for sale in eligible_sales:

        advance_amount = sale.earning * 0.10

        payout = Payout(
            sale_id=sale.id,
            user_id=sale.user_id,
            payout_type="ADVANCE",
            amount=advance_amount,
            status="SUCCESS"
        )

        db.add(payout)

        user = db.query(User).filter(User.id == sale.user_id).first()

        if user:
            user.withdrawable_balance += advance_amount

        sale.advance_paid = True

        processed += 1

    db.commit()

    return {
        "message": "Advance payout completed",
        "processed_sales": processed
    }
    
@router.get("/sales")
def get_sales(db: Session = Depends(get_db)):
    return db.query(Sale).all()

@router.get("/payouts")
def get_payouts(db: Session = Depends(get_db)):
    return db.query(Payout).all()

@router.patch("/sales/{sale_id}")
def update_sale_status(
    sale_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    sale = db.query(Sale).filter(Sale.id == sale_id).first()

    if not sale:
        return {"message": "Sale not found"}

    if sale.status == "approved":
        return {
            "message": "Sale already approved"
        }

    if sale.status == "rejected":
        return {
            "message": "Sale already rejected"
        }

    if status.lower() == "approved":

        remaining_amount = sale.earning * 0.90

        payout = Payout(
            sale_id=sale.id,
            user_id=sale.user_id,
            payout_type="FINAL",
            amount=remaining_amount,
            status="SUCCESS"
        )

        db.add(payout)

        user = db.query(User).filter(User.id == sale.user_id).first()

        if user:
            user.withdrawable_balance += remaining_amount

        sale.status = "approved"

    elif status.lower() == "rejected":

        sale.status = "rejected"

    else:
        return {"message": "Invalid status"}

    db.commit()

    return {
        "message": f"Sale {status}"
    }
    
@router.post("/withdraw")
def withdraw_money(
    request: WithdrawRequest,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(User.id == request.user_id).first()

    if not user:
        return {"message": "User not found"}

    if user.withdrawable_balance < request.amount:
        return {"message": "Insufficient balance"}

    last_withdrawal = (
        db.query(Withdrawal)
        .filter(Withdrawal.user_id == request.user_id)
        .order_by(Withdrawal.created_at.desc())
        .first()
    )

    if last_withdrawal:
        if datetime.now() - last_withdrawal.created_at < timedelta(hours=24):
            return {
                "message": "Only one withdrawal allowed in 24 hours"
            }

    withdrawal = Withdrawal(
        user_id=request.user_id,
        amount=request.amount,
        status="SUCCESS"
    )

    db.add(withdrawal)

    user.withdrawable_balance -= request.amount

    db.commit()

    return {
        "message": "Withdrawal Successful"
    }
    
@router.get("/withdrawals")
def get_withdrawals(db: Session = Depends(get_db)):
    return db.query(Withdrawal).all()

@router.patch("/withdrawals/{withdrawal_id}/fail")
def fail_withdrawal(
    withdrawal_id: int,
    db: Session = Depends(get_db)
):
    withdrawal = db.query(Withdrawal).filter(
        Withdrawal.id == withdrawal_id
    ).first()

    if not withdrawal:
        return {"message": "Withdrawal not found"}

    if withdrawal.status == "FAILED":
        return {"message": "Already failed"}

    user = db.query(User).filter(
        User.id == withdrawal.user_id
    ).first()

    if user:
        user.withdrawable_balance += withdrawal.amount

    withdrawal.status = "FAILED"

    db.commit()

    return {
        "message": "Withdrawal marked as failed. Amount credited back."
    }