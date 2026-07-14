from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hoku Health Care Backend Running"}
