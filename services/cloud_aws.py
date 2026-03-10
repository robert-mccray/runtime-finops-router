from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/compute")
def process_request():
    return {"status": "success", "provider": "AWS", "region": "AWS-US-EAST-1"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)