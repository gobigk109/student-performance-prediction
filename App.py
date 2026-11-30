from fastapi import FastAPI

app = FastAPI(title="Student Performance Prediction API")

@app.get("/")
def home():
    return {"message": "Student Performance API is running"}

@app.get("/predict")
def predict(hours: float):
    if hours >= 6:
        result = "Good Performance"
    else:
        result = "Needs Improvement"

    return {
        "study_hours": hours,
        "prediction": result
    }
