# DeepKlarity — LLM Wiki Quiz Generator

This repository contains a FastAPI backend and a minimal React frontend that together implement the Wiki Quiz Generator assignment.

See backend/.env.example for environment variables. By default the project is configured to use PostgreSQL (set DATABASE_URL accordingly).

Quick start (backend):
- cd backend
- python -m venv venv
- source venv/bin/activate
- pip install -r requirements.txt
- create .env from .env.example and set values
- uvicorn app.main:app --reload --port 8000

Quick start (frontend):
- cd frontend
- npm install
- set VITE_API_BASE if necessary
- npm run dev

