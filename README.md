# Agentic FacilityOps AI
AI-powered facility monitoring, predictive analytics and energy cost optimization.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```
Open http://localhost:8501.

## Features
- Energy monitoring and anomaly detection
- Energy forecasting and occupancy trend prediction
- Energy, Occupancy, Security and Cost Optimization agents
- Multi-agent orchestration
- Streamlit dashboard and downloadable reports
- Docker deployment and tests

**Data:** Included CSV is synthetic demo data. Replace it with approved facility/BMS data before real use. Security event counts are indicators for human review, not proof of wrongdoing. Savings are estimates, not guarantees.

## Docker
```bash
docker build -t facilityops-ai .
docker run --rm -p 8501:8501 facilityops-ai
```
## Tests
```bash
pytest -q
```
