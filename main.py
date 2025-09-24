from fastapi import FastAPI
from api import auth, stocks, news, websocket
from services.news_fetcher import start_news_scheduler

app = FastAPI(title="Stock Market Backend")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(stocks.router, prefix="/stocks", tags=["Stocks"])
app.include_router(news.router, prefix="/news", tags=["News"])
app.include_router(websocket.router, tags=["WebSocket"])

@app.on_event("startup")
async def startup_event():
    await start_news_scheduler()
