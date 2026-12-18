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
docker build -t facilityops-ai 

## 1. Project Overview

Agentic FacilityOps AI is an intelligent, AI-powered facility management platform designed to automate and optimize modern facility operations.

The system integrates Machine Learning, intelligent agents, predictive analytics, and automated decision-making to monitor facility performance, analyze energy consumption, detect unusual activities, predict future requirements, and reduce operational costs.

The platform uses a multi-agent architecture in which specialized AI agents collaborate to monitor different facility operations and provide intelligent recommendations.

The ultimate objective is to transform traditional facility management into a smart, automated, and energy-efficient ecosystem.

## 2. Problem Statement

Traditional facility management systems face several challenges:

- High electricity and operational costs.
- Lack of real-time energy monitoring.
- Difficulty identifying abnormal energy consumption.
- Inefficient occupancy management.
- Limited predictive maintenance capabilities.
- Manual security and facility monitoring.
- Lack of centralized operational intelligence.

These problems lead to increased expenses, inefficient resource utilization, and delayed decision-making.

## 3. Proposed Solution

Agentic FacilityOps AI addresses these challenges through an integrated intelligent facility management solution.

The system provides:

1. Real-time energy consumption monitoring.
2. AI-based anomaly detection.
3. Machine Learning-based energy prediction.
4. Occupancy and security monitoring.
5. Intelligent operational recommendations.
6. Autonomous agent-based facility management.
7. Energy cost optimization.
8. Centralized executive dashboard.
9. Automated facility intelligence reports.

## 4. Project Architecture

The proposed system follows a four-layer architecture.

### Layer 1 – Data Collection
- Energy consumption data.
- Occupancy information.
- Security monitoring data.
- Facility operational information.

### Layer 2 – AI and Machine Learning
- Data preprocessing.
- Anomaly detection.
- Energy forecasting.
- Occupancy prediction.
- Model validation.

### Layer 3 – Multi-Agent Intelligence
- Occupancy Agent.
- Security Agent.
- Energy Monitoring Agent.
- Cost Optimization Agent.
- Cross-Agent Orchestrator.

### Layer 4 – Application and Deployment
- Streamlit dashboard.
- Facility intelligence reports.
- Decision support.
- Docker-based deployment.

## 5. Project Milestones

### Milestone 1 – Foundation

**Objective:** Establish the basic intelligent facility monitoring infrastructure.

Functionalities:

**1. Energy Monitoring**
- Monitor electricity consumption.
- Analyze energy usage patterns.
- Track consumption trends.
- Identify high-energy-consuming areas.

**2. Anomaly Detection**
- Identify unusual energy consumption.
- Detect unexpected changes in usage.
- Generate anomaly alerts.

**3. Energy Prediction**
- Forecast future energy requirements.
- Analyze historical consumption.
- Identify potential energy demand patterns.

**4. Occupancy Monitoring**
- Monitor facility occupancy.
- Analyze space utilization.
- Identify occupancy trends.

**5. Security Monitoring**
- Monitor facility security-related events.
- Identify suspicious activity indicators.
- Generate security alerts.

### Milestone 2 – Intelligent Analysis

**Objective:** Apply Machine Learning and predictive analytics to improve facility decision-making.

Functionalities:

**1. Energy Consumption Analysis**
- Daily and monthly consumption analysis.
- Peak energy usage identification.
- Energy trend analysis.

**2. Occupancy Prediction**
- Predict expected facility occupancy.
- Analyze historical occupancy patterns.
- Support resource planning.

**3. Model Validation**
- Evaluate prediction performance.
- Calculate MAE, RMSE and R² where appropriate.
- Compare actual and predicted values.

**4. Smart Recommendations**
- Recommend energy-saving opportunities.
- Identify inefficient resource utilization.
- Provide data-driven operational suggestions.

### Milestone 3 – Agent-Based Operations

**Objective:** Introduce intelligent agents to automate facility monitoring and operational decision support.

**1. Occupancy Agent**

Responsibilities:
- Analyze occupancy information.
- Predict space utilization.
- Identify underutilized areas.
- Recommend resource adjustments.

**2. Security Agent**

Responsibilities:
- Analyze security-related events.
- Identify suspicious patterns.
- Generate alerts.
- Support facility security monitoring.

**3. Energy Monitoring Agent**

Responsibilities:
- Monitor energy consumption.
- Detect abnormal usage.
- Analyze energy trends.
- Share insights with other agents.

**4. Intelligent Facility Monitoring**

The agents collaborate to provide centralized monitoring and intelligent operational insights.

### Milestone 4 – Cost Optimization and Deployment

**Objective:** Integrate all intelligent agents into a unified platform and optimize facility operational costs.

**1. Cost Optimization Agent**
- Analyze energy expenses.
- Identify cost-saving opportunities.
- Recommend optimized energy usage.
- Estimate potential savings.

**2. Cross-Agent Orchestration**
- Coordinate communication between agents.
- Combine information from different agents.
- Prioritize operational alerts.
- Generate unified recommendations.

**3. Executive Dashboard**

The dashboard provides:
- Total energy consumption.
- Estimated energy expenditure.
- Energy prediction results.
- Occupancy statistics.
- Anomaly alerts.
- Security alerts.
- Cost optimization recommendations.

**4. Facility Intelligence Reports**
- Energy performance reports.
- Occupancy analysis reports.
- Security monitoring summaries.
- Cost optimization reports.
- Agent activity summaries.

**5. Docker Deployment**
- Containerized application deployment.
- Dependency management.
- Consistent execution environment.
- Simplified application setup.

## 6. Multi-Agent Workflow

The proposed agent workflow:

1. Facility data is collected.
2. Data preprocessing prepares the information for analysis.
3. ML models analyze energy and occupancy patterns.
4. Specialized agents process their respective information.
5. The orchestrator coordinates agent outputs.
6. The Cost Optimization Agent evaluates possible improvements.
7. Recommendations and alerts are presented through the dashboard.

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data processing |
| Machine Learning | Prediction and anomaly detection |
| Scikit-learn | ML model development |
| Streamlit | Interactive dashboard |
| Docker | Application deployment |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |

## 8. Proposed Repository Structure

```text
Agentic_FacilityOps_AI/
│
├── Milestone_1/
│   ├── datasets/
│   ├── data_preprocessing.py
│   ├── energy_monitoring.py
│   ├── anomaly_detection.py
│   ├── energy_prediction.py
│   ├── occupancy_monitoring.py
│   └── security_monitoring.py
│
├── Milestone_2/
│   ├── energy_analysis.py
│   ├── occupancy_prediction.py
│   ├── model_training.py
│   ├── model_validation.py
│   └── smart_recommendations.py
│
├── Milestone_3/
│   ├── occupancy_agent.py
│   ├── security_agent.py
│   ├── energy_agent.py
│   └── agent_orchestrator.py
│
├── Milestone_4/
│   ├── cost_optimization_agent.py
│   ├── cross_agent_orchestration.py
│   ├── executive_dashboard.py
│   └── facility_reports.py
│
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

*This is a proposed expanded structure. Actual filenames should be aligned with the existing implementation.*

## 9. Expected Outcomes

- Improved energy consumption visibility.
- Early identification of unusual energy usage.
- Better occupancy management.
- Intelligent security event monitoring.
- Reduced unnecessary energy expenditure.
- Improved operational efficiency.
- Centralized facility intelligence.
- Faster and more informed decision-making.

## 10. Future Enhancements

- IoT sensor integration.
- Real-time facility data streaming.
- Large Language Model-powered facility assistant.
- Predictive maintenance.
- Automated HVAC optimization.
- Integration with Building Management Systems (BMS).
- Cloud deployment.
- Advanced agent collaboration.

## 11. Project Goal

The primary goal of Agentic FacilityOps AI is to create a smart, autonomous, and energy-efficient facility management ecosystem through Artificial Intelligence, Machine Learning, predictive analytics, and multi-agent collaboration.

By combining intelligent monitoring, automated decision support, and energy cost optimization, the system aims to improve facility performance while reducing operational expenses.

---

**Project Name:** Agentic FacilityOps AI  
**Domain:** Artificial Intelligence | Smart Facility Management | Energy Optimization  
**Core Technologies:** Python, Machine Learning, Pandas, Streamlit, Docker  
**Architecture:** Multi-Agent AI System
docker run --rm -p 8501:8501 facilityops-ai
```
## Tests
```bash
pytest -q
```
