from fastapi import FastAPI
import requests, os
from database import Base, engine, SessionLocal
from models import News
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

@app.get("/")
def home():
    return {"message": "World News API is running"}

@app.get("/news")
def get_news():
    if not NEWS_API_KEY:
        return {"error": "NEWS_API_KEY is missing"}

    url = f"https://newsapi.org/v2/top-headlines?language=en&pageSize=10&apiKey={NEWS_API_KEY}"
    response = requests.get(url).json()

    if "articles" not in response:
        return {"error": response}

    articles = response["articles"]

    db = SessionLocal()
    db.query(News).delete()

    for a in articles:
        news = News(
            title=a.get("title"),
            description=a.get("description"),
            url=a.get("url")
        )
        db.add(news)

    db.commit()
    return articles

