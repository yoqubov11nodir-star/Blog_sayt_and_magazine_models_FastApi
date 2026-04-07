from fastapi import APIRouter

router = APIRouter(prefix="/blog", tags=["Blog"])

@router.get("/posts")
def get_posts():
    return {"data": "Barcha postlar ro'yxati"}

@router.post("/posts")
def create_post():
    return {"message": "Post yaratildi"}