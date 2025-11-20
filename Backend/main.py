from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

# Load environment variables
env_path =r"D:\Mini_project_Agentic_SEO\Backend\.env"
load_dotenv(env_path)

# Import Routers
from routers import analyze, optimize, competitor, export, keywords

app = FastAPI(title="AI-SEO-Optimizer API")

# Configure CORS - Essential for Frontend/Backend communication
origins = [
    os.getenv("SERVER_HOST", "http://localhost:3000"), # Default React dev server
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API Routers
app.include_router(analyze.router, tags=["Analysis"])
app.include_router(optimize.router, tags=["Optimization"])
app.include_router(competitor.router, tags=["Competitor"])
app.include_router(export.router, tags=["Export"])
app.include_router(keywords.router, tags=["Keywords"])

@app.get("/")
def read_root():
    return {"message": "AI-SEO-Optimizer API is running!"}