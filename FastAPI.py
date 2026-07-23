from fastapi import FastAPI

app = FastAPI()

# Home endpoint
@app.get("/")
def home():
    return {"message": "Hello API"}

# Addition endpoint
@app.get("/add")
def add(a: int, b: int):
    return {
        "a": a,
        "b": b,
        "sum": a + b
    }