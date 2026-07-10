# AI CV System

AI-based CV tailoring, cover letter generation, and interview Q&A assistant. The app compares a CV against a job description and returns match analysis, improvement suggestions, cover letters, and interview questions.

## Tech Stack

- **Frontend:** React + Vite (served with nginx in Docker)
- **Backend:** FastAPI + LangChain + OpenAI
- **Database:** MongoDB
- **Vector store:** FAISS (optional RAG over knowledge base)

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Quick Start (Docker)

1. **Clone the repository**

   ```bash
   git clone https://github.com/zamanmohamed/ai-cvsystem.git
   cd ai-cvsystem
   ```

2. **Create your environment file**

   ```bash
   copy .env.example .env
   ```

   On macOS/Linux:

   ```bash
   cp .env.example .env
   ```

3. **Add your OpenAI API key** to `.env`:

   ```env
   OPENAI_API_KEY=your-openai-api-key
   ```

4. **Start all services**

   ```bash
   docker compose up --build
   ```

   Run in the background:

   ```bash
   docker compose up --build -d
   ```

5. **Open the app**

   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Health check: http://localhost:8000/health
   - API docs: http://localhost:8000/docs

## Environment Variables

Copy `.env.example` to `.env` at the project root. Docker Compose reads from the root `.env` file.

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | *(required)* |
| `OPENAI_MODEL` | OpenAI model name | `gpt-4o-mini` |
| `OPENAI_TEMPERATURE` | Model temperature | `0.2` |
| `MONGO_DB_NAME` | MongoDB database name | `cv_qa_assistant` |
| `VECTOR_DB_TYPE` | Vector store type | `faiss` |
| `MAX_UPLOAD_SIZE_MB` | Max CV upload size (MB) | `5` |

> **Note:** `MONGO_URI` is set automatically by Docker Compose to use the local MongoDB container (`mongodb://mongodb:27017`). You do not need to configure Atlas for Docker.

## Project Structure

```
.
├── backend/          # FastAPI application
│   ├── app/          # Routes, services, models, prompts
│   ├── knowledge_base/
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/         # React + Vite application
│   ├── src/
│   ├── Dockerfile
│   └── nginx.conf
├── docker-compose.yml
├── .env.example
└── README.md
```

## Useful Docker Commands

```bash
# Stop services
docker compose down

# Stop and remove database volume
docker compose down -v

# Rebuild after code changes
docker compose up --build

# View logs
docker compose logs -f

# View logs for a single service
docker compose logs -f backend
```

## Local Development (Without Docker)

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

Create `backend/.env` from `backend/.env.example` and set your variables, then run:

```bash
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
```

Create `frontend/.env` from `frontend/.env.example`, then run:

```bash
npm run dev
```

The frontend dev server runs at http://localhost:5173.

## Security

- **Never commit** `.env` files with real API keys
- Only `.env.example` files (with placeholders) belong in git
- Rotate your OpenAI key immediately if it was ever exposed
