from fastapi import FastAPI
import random
import uvicorn

app = FastAPI()

@app.get("/prices")
def get_spot_prices():
    # Simulate real-time price fluctuation per 1k requests
    return {
        "aws_us_east_1": round(random.uniform(0.01, 0.08), 4),
        "azure_west_us": round(random.uniform(0.01, 0.08), 4)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8003)
    