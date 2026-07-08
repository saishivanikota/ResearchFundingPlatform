from fastapi import FastAPI

app = FastAPI(
    title="Research Funding & Innovation Platform",
    description="Backend API for the Research Funding & Innovation Platform",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {
        "status": "success",
        "message": "Welcome to Research Funding & Innovation Platform 🚀"
    }