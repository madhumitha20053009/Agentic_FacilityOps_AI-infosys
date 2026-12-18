import streamlit as st, pandas as pd, matplotlib.pyplot as plt
from facilityops.core import load_data,demo_data,anomalies,forecast,occupancy_forecast,recommendations
from facilityops.agents import FacilityOrchestrator
st.set_page_config(page_title="Agentic FacilityOps AI",page_icon="🏢",layout="wide")
st.title("🏢 Agentic FacilityOps AI")
st.caption("AI-powered facility monitoring and energy cost optimization")
with st.sidebar:
    tariff=st.number_input("Electricity tariff (₹/kWh)",min_value=.1,value=8.0,step=.5)
    horizon=st.slider("Forecast horizon (hours)",12,72,24)
    upload=st.file_uploader("Upload facility CSV",type="csv")
try:
    d=pd.read_csv(upload,parse_dates=["timestamp"]) if upload else load_data()
except Exception:
    d=demo_data()
needed={"timestamp","energy_kwh","occupancy","temperature_c","security_events","facility_zone"}
if not needed.issubset(d.columns):
    st.error(f"CSV must contain: {', '.join(sorted(needed))}"); st.stop()
d["timestamp"]=pd.to_datetime(d.timestamp)
for c in ["energy_kwh","occupancy","temperature_c","security_events"]: d[c]=pd.to_numeric(d[c],errors="coerce")
d=d.dropna(subset=["timestamp","energy_kwh","occupancy"]).sort_values("timestamp")
if len(d)<10: st.warning("Upload at least 10 valid rows."); st.stop()
a=anomalies(d); total=d.energy_kwh.sum()
c=st.columns(4); c[0].metric("Total Energy",f"{total:,.1f} kWh"); c[1].metric("Estimated Cost",f"₹{total*tariff:,.0f}"); c[2].metric("Anomalies",int(a.anomaly.sum())); c[3].metric("Avg Occupancy",f"{d.occupancy.mean():.0f}")
t1,t2,t3,t4,t5=st.tabs(["Overview","Predictive Analytics","AI Agents","Cost Optimization","Reports"])
with t1:
    fig,ax=plt.subplots(); ax.plot(d.timestamp,d.energy_kwh); ax.scatter(a.loc[a.anomaly,"timestamp"],a.loc[a.anomaly,"energy_kwh"],marker="x"); ax.set_ylabel("Energy kWh"); fig.autofmt_xdate(); st.pyplot(fig); plt.close(fig)
    st.subheader("Average occupancy by zone"); st.bar_chart(d.groupby("facility_zone").occupancy.mean())
    st.subheader("Detected anomalies"); st.dataframe(a[a.anomaly],use_container_width=True)
with t2:
    try:
        f,m=forecast(d,horizon); st.subheader("Energy forecast"); st.line_chart(f.set_index("timestamp").predicted_energy_kwh); st.write("Chronological holdout metrics"); st.json({k:round(float(v),3) for k,v in m.items()})
    except Exception as e: st.warning(str(e))
    st.subheader("Occupancy forecast"); st.line_chart(occupancy_forecast(d,horizon).set_index("timestamp").predicted_occupancy)
with t3:
    for x in FacilityOrchestrator().run(d,tariff):
        with st.expander(x["agent"]+" — "+x["status"],expanded=True): st.write(x["summary"]); st.json(x["details"])
with t4:
    r=recommendations(d,tariff); st.dataframe(r,use_container_width=True); st.metric("Illustrative monthly savings",f"₹{r.estimated_monthly_saving_inr.sum():,.0f}"); st.caption("Indicative estimates only; savings are not guaranteed.")
with t5:
    summary=pd.DataFrame([{"records":len(d),"total_energy_kwh":total,"estimated_cost_inr":total*tariff,"anomaly_records":int(a.anomaly.sum()),"average_occupancy":d.occupancy.mean(),"security_events":d.security_events.sum()}])
    st.dataframe(summary); st.download_button("Download summary CSV",summary.to_csv(index=False),"facility_summary.csv")
    st.download_button("Download analyzed data CSV",a.to_csv(index=False),"facility_data.csv")
    st.download_button("Download recommendations CSV",recommendations(d,tariff).to_csv(index=False),"recommendations.csv")
