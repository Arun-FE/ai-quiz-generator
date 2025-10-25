# AI Quiz Generator

## Backend (FastAPI)
1. cd backend
2. python -m venv venv
3. source venv/bin/activate   # or venv\Scripts\activate on Windows
4. pip install -r requirements.txt
5. copy `.env.example` to `.env` and set `SQLALCHEMY_DATABASE_URL` and `GEMINI_API_KEY`
6. Ensure your MySQL/Postgres DB exists and is accessible
7. Run:
   uvicorn main:app --reload --host 0.0.0.0 --port 8000

## Frontend (React + Vite)
1. cd frontend
2. npm install
3. create `.env` or set VITE_API_BASE if your backend isn't at default http://localhost:8000
4. npm run dev
5. Open http://localhost:5173 (or the port Vite shows)

## Notes
- Backend uses FastAPI and SQLAlchemy. DB model `quizzes` stores the scraped article plus `full_quiz_data` as JSON string.
- Replace GEMINI_API_KEY in `.env`.
- Node.js is used only for frontend tooling (React + Tailwind). **Backend must not use Node.js**.
