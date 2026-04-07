from fastapi import APIRouter

router = APIRouter(prefix="/shop")

@router.get("/products")
def get_products():
    return {"data": "Mahsulotlar ro'yxati"}

@router.post("/order")
def make_order():
    return {"message": "Buyurtma qabul qilindi"}