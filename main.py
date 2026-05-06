from fastapi import FastAPI
from api.routes import users, transactions
from db.base import Base
from db.session import engine

app = FastAPI(title="Spendings API")
Base.metadata.create_all(bind=engine)
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(transactions.router, prefix="/transactions", tags=["Transactions"])