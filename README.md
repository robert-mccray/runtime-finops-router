# 🔀 AI-Driven Runtime FinOps Router

Traditional FinOps is reactive (dashboards showing last month's cloud waste). This project introduces **Predictive Runtime FinOps**, an intelligent API Gateway that dynamically shifts multi-cloud traffic in real-time based on fluctuating spot-instance pricing and network telemetry.

## 🏗️ Architecture
1. **The Market:** A mock pricing API simulating real-time compute cost fluctuations across AWS and Azure.
2. **The Telemetry:** Simulated network latency metrics representing regional health.
3. **The AI Gateway:** A FastAPI reverse proxy integrated with a local, air-gapped Llama-3 LLM. The AI acts as an autonomous Cloud Economist, evaluating the complex trade-off between cost-per-request and latency to make millisecond routing decisions.

## 🚀 How to Run Locally
1. Start the mock Cloud Providers (Terminal 1 & 2): `python services/cloud_aws.py` & `python services/cloud_azure.py`
2. Start the Pricing Market (Terminal 3): `python services/market_api.py`
3. Start the AI Router (Terminal 4): `python app/router.py`
4. Send traffic (Terminal 5): `curl http://localhost:8000/process`