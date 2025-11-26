from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from symptom_checker import SymptomChecker
import os

app = FastAPI(
    title="Symptom Checker API",
    description="AI-powered symptom checker using Google Gemini",
    version="1.0.0"
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize SymptomChecker
try:
    checker = SymptomChecker()
except Exception as e:
    print(f"Warning: Failed to initialize SymptomChecker: {e}")
    checker = None

class SymptomRequest(BaseModel):
    symptoms: str

@app.get("/")
def read_root():
    return FileResponse('static/index.html')

@app.post("/analyze")
def analyze_symptoms(request: SymptomRequest):
    if not checker:
        raise HTTPException(status_code=500, detail="Symptom Checker service is not available (check API key).")
    
    if not request.symptoms:
        raise HTTPException(status_code=400, detail="Symptoms cannot be empty.")

    try:
        result = checker.analyze_symptoms(request.symptoms)
        return {"analysis": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)