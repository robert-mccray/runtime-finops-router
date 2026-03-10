import httpx
from fastapi import FastAPI
from rich.console import Console
from rich.panel import Panel
import random

app = FastAPI()
console = Console()

# 1. THE AI FINOPS STRATEGY
class AIFinOpsStrategy:
    @staticmethod
    async def get_best_route(client: httpx.AsyncClient, prices: dict, telemetry: dict) -> str:
        prompt = f"""
        You are an autonomous Cloud FinOps Architect.
        Current Prices per 1k requests: AWS: ${prices.get('aws_us_east_1')} | Azure: ${prices.get('azure_west_us')}
        Current Latency: AWS: {telemetry.get('aws_latency')}ms | Azure{telemetry.get('azure_latency')}ms

        Rule: Route to the cheapest provider. However, if the price difference is less than $0.02, prefer the provider with the lowest latency to preserve user experience.

        Respond with ONLY the exact word "aws" or "azure". Do not include any other text or punctuation.
        """

        payload = {
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }

        try:
            # Query the local air-gapped LLM
            res = await client.post("http://localhost:11434/api/generate", json=payload, timeout=10.0)
            ai_decision = res.json().get("response", "").strip().lower()

            # Sanitize output (just in case)
            if "azure" in ai_decision:
                return "azure"
            return "aws"
        
        except Exception as e:
            # Fallback to simple math if AI is unreachable
            aws_p = prices.get("aws_us_east_1", 999)
            az_p = prices.get("azure_west_us", 999)
            return "aws" if aws_p <= az_p else "azure"
        
# 2. Configuration
MARKET_URL = "http://localhost:8003/prices"
PROVIDERS = {
    "aws": "http://localhost:8001/compute",
    "azure": "http://localhost:8002/compute"
}

@app.get("/process")
async def route_traffic():
    try:
        async with httpx.AsyncClient() as client:
            # 1. get Prices
            market_res = await client.get(MARKET_URL)
            prices = market_res.json()

            # 2. Simulate Network Telemetry (Random Latency Spike)
            telemetry = {
                "aws_latency": random.randint(20, 600),
                "azure_latency": random.randint(20, 600)
            }

            # 3. Ask Llama-3 to make the routing decision
            target = await AIFinOpsStrategy.get_best_route(client, prices, telemetry)

            # 4. Beautiful Terminal Output
            console.print(Panel(
                f"[bold yellow]MARKET DATA:[/bold yellow] AWS: ${prices['aws_us_east_1']} | Azure: ${prices['azure_west_us']}\n"
                f"[bold magenta]TELEMETRY:[/bold magenta] AWS: {telemetry['aws_latency']}ms | Azure: {telemetry['azure_latency']}ms\n"
                f"[bold green]AI DECISION: [/bold green] Routing to [bold cyan]{target.upper()}[/bold cyan]",
                title=" AI-DRIVEN Runtime FinOps Router", border_style="bright_blue"
            ))

            # 5. Forward Request
            response = await client.get(PROVIDERS[target])
            return {
                "routing_logic": "Llama-3 Evaluated",
                "decision": target,
                "context": {"prices": prices, "latency": telemetry},
                "upstream": response.json()
            }
    except Exception as e:
        console.print(f"[bold red]ERROR:[/bold red] {str(e)}")
        return {"error": str(e)}
    
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)