from fastapi import APIRouter, HTTPException
from database import SessionLocal
from models import User, Product, Deal
import requests

router = APIRouter()
db = SessionLocal()

CRYPTBOT_API_KEY = "YOUR_CRYPTBOT_API_KEY"
CRYPTBOT_URL = "https://pay.crypt.bot/api/createInvoice"

# Все продукты
@router.get("/products")
def get_products():
    return db.query(Product).all()

# Добавить продукт
@router.post("/products")
def add_product(product: dict):
    new_product = Product(**product)
    db.add(new_product)
    db.commit()
    return {"status": "added"}

# Купить товар (escrow)
@router.post("/buy/{deal_id}")
def buy(deal_id: int):
    deal = db.query(Deal).filter(Deal.id == deal_id).first()
    buyer = db.query(User).filter(User.id == deal.buyer_id).first()
    if buyer.balance < deal.price:
        raise HTTPException(status_code=400, detail="Недостаточно средств")
    
    # Создаем крипто-счет через CryptoBot
    payload = {
        "amount": deal.price,
        "currency": "USDT",
        "payload": f"deal_{deal.id}",
        "api_key": CRYPTBOT_API_KEY
    }
    r = requests.post(CRYPTBOT_URL, json=payload)
    if r.status_code != 200:
        raise HTTPException(status_code=500, detail="CryptoBot API error")
    
    invoice = r.json()
    
    buyer.balance -= deal.price
    deal.escrow = deal.price
    deal.status = "paid"
    db.commit()
    return {"status": "Оплата проведена, деньги заморожены", "invoice": invoice}

# Подтвердить сделку (выплата продавцу)
@router.post("/confirm/{deal_id}")
def confirm(deal_id: int):
    deal = db.query(Deal).filter(Deal.id == deal_id).first()
    seller = db.query(User).filter(User.id == deal.seller_id).first()
    seller.balance += deal.escrow
    deal.escrow = 0
    deal.status = "completed"
    db.commit()
    return {"status": "Сделка завершена, деньги переведены"}

# Возврат денег админом
@router.post("/admin/refund/{deal_id}")
def refund(deal_id: int, admin_id: int):
    admin = db.query(User).filter(User.id == admin_id, User.is_admin==True).first()
    if not admin:
        raise HTTPException(status_code=403, detail="Нет прав")
    deal = db.query(Deal).filter(Deal.id == deal_id).first()
    buyer = db.query(User).filter(User.id == deal.buyer_id).first()
    buyer.balance += deal.escrow
    deal.escrow = 0
    deal.status = "refunded"
    db.commit()
    return {"status": "Деньги возвращены покупателю"}

# Профиль пользователя
@router.get("/profile/{user_id}")
def profile(user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    deals = db.query(Deal).filter((Deal.buyer_id==user_id) | (Deal.seller_id==user_id)).all()
    return {
        "user": {"id": user.id, "username": user.username, "balance": user.balance},
        "deals": [{"id": d.id, "product_id": d.product_id, "status": d.status, "price": d.price} for d in deals]
    }

# Все пользователи (админ)
@router.get("/admin/users")
def all_users(admin_id: int):
    admin = db.query(User).filter(User.id==admin_id, User.is_admin==True).first()
    if not admin:
        raise HTTPException(status_code=403, detail="Нет прав")
    users = db.query(User).all()
    return [{"id": u.id, "username": u.username, "balance": u.balance} for u in users]
