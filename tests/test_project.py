from facilityops.core import demo_data,anomalies,forecast,recommendations
from facilityops.agents import FacilityOrchestrator
def test_demo_and_anomaly():
    d=demo_data(240); assert len(d)==240; assert "anomaly" in anomalies(d)
def test_agents():
    assert len(FacilityOrchestrator().run(demo_data(240),8))==4
def test_forecast():
    f,m=forecast(demo_data(240),12); assert len(f)==12 and "MAE" in m
def test_recommendations():
    assert "priority" in recommendations(demo_data(240),8)
