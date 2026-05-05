from fastapi import FastAPI
from api.routes import users
from db.base import Base
from db.session import engine

app = FastAPI(title="Spendings API")
Base.metadata.create_all(bind=engine)
app.include_router(users.router, prefix="/users", tags=["Users"])