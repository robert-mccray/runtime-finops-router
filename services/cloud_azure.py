from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/computer")
def process_request():
    return {"status": "success", "provider": "AZURE", "region": "west-us"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8002)
    