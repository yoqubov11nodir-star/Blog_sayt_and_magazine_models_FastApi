from fastapi import FastAPI
from database import engine, Base
from blog.router import router as blog_router
from shop.router import router as shop_router
import blog.models as blog_models
import shop.models as shop_models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Api project")

app.include_router(blog_router)
app.include_router(shop_router)

@app.get("/")
def home():
    return {"status": "Hammasi joyida. /docs ga o'tib tekshiring."}