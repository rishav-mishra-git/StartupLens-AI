from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from startup_agent import analyze_startup

# Initialize FastAPI
app = FastAPI(
    title="StartupLens AI",
    description="AI-powered startup research and analysis",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define request structure
class StartupRequest(BaseModel):
    startup_idea: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to StartupLens AI",
        "status": "Running"
    }


# Startup analysis endpoint
@app.post("/analyze")
def analyze(request: StartupRequest):

    if not request.startup_idea.strip():
        raise HTTPException(
            status_code=400,
            detail="Startup idea cannot be empty"
        )

    try:
        result = analyze_startup(request.startup_idea)
        return result

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Startup analysis failed"
        )
