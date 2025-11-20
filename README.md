# AI-SEO-Optimizer

This is a full-stack SEO optimization platform using React/Next.js (Frontend) and FastAPI (Backend) with AI-powered features from OpenAI.

## 🚀 How to Run

This project is in two parts: `backend` and `frontend`. You must run both at the same time in two separate terminals.

### 1. Backend (FastAPI)

1.  Navigate to the `backend/` directory:
    ```bash
    cd backend
    ```
2.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Copy `.env.example` to `.env` and fill in your API keys (OpenAI & Serper).
4.  Run the server:
    ```bash
    uvicorn main:app --reload --port 8000
    ```

### 2. Frontend (React/Next.js)

1.  Navigate to the `frontend/` directory:
    ```bash
    cd frontend
    ```
2.  Install Node dependencies:
    ```bash
    npm install
    ```
3.  Run the development server:
    ```bash
    npm run dev
    ```

The application will be accessible at `http://localhost:3000`.