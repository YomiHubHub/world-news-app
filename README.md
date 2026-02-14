World News Daily – Dockerized Full-Stack News Application

A simple, beautiful, and production-style full-stack application that delivers daily world news using a free external API. The system is containerized with Docker and uses PostgreSQL for persistent storage.

🚀 Features

🌐 Fetches real-time global news from NewsAPI

⚙️ FastAPI backend with PostgreSQL storage

🎨 Beautiful responsive frontend (HTML, CSS, JavaScript)

🐳 Fully Dockerized (Dockerfile + Docker Compose)

🔐 Environment variables for secrets

📦 Persistent PostgreSQL volumes

🌐 Docker networking between services

🏗️ Architecture Overview

Frontend (Nginx) → FastAPI Backend → PostgreSQL → NewsAPI.org

📁 Project Structure
world-news-app/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── docker-compose.yml
├── .env
└── README.md

🔐 Environment Variables

Create a .env file:

POSTGRES_DB=newsdb
POSTGRES_USER=newsuser
POSTGRES_PASSWORD=newspassword
DB_HOST=postgres
DB_PORT=5432

NEWS_API_KEY=YOUR_NEWSAPI_KEY

🐳 Run the Application
docker compose up --build

🌐 Access the Services
Service	URL
Frontend	http://localhost:8080

Backend API	http://localhost:8000/news

PostgreSQL	localhost:5432
🛠️ Tech Stack

FastAPI

PostgreSQL

Docker & Docker Compose

HTML, CSS, JavaScript

Nginx

NewsAPI.org

📈 Future Improvements

Redis caching to avoid API rate limits

Daily scheduled refresh with Cron

React/Next.js frontend

User authentication and bookmarks

Kubernetes deployment

CI/CD pipeline with GitHub Actions

👨‍💻 Author

Yomi Olowu
Country Manager at Accede | Cloud & DevOps Enthusiast