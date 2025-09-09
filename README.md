# Vector Search Service — Day 1

## Prasyarat

- Python 3.11+
- Docker Desktop
- Git (opsional)

## Setup cepat
```bash
# 1) clone & masuk folder
git clone <repo-anda> vector-search-service
cd vector-search-service

# 2) Python venv
python -m venv venv 
atau
py -m venv venv
# Windows:
#   .venv\Scripts\activate
# Linux/Mac:
#   source .venv/bin/activate

# 3) Install deps
pip install -r requirements.txt

# 4) Env
copy .env.example .env   # Windows (PowerShell: cp .env.example .env)
# isi jika perlu, default Qdrant lokal sudah cukup

# 5) Jalankan Qdrant
docker compose -f infra/docker-compose.yml up -d

# 6) Jalankan API dev
python -m uvicorn app.main:app --reload
```

## Cek

- FastAPI docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health