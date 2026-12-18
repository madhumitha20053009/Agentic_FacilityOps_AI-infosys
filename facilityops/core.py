import pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

REQUIRED=["timestamp","energy_kwh","occupancy","temperature_c","security_events","facility_zone"]
def load_data(path="data/facility_sensor_data.csv"):
    d=pd.read_csv(path,parse_dates=["timestamp"])
    missing=set(REQUIRED)-set(d.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    for c in REQUIRED[1:5]: d[c]=pd.to_numeric(d[c],errors="coerce")
    return d.dropna(subset=["timestamp","energy_kwh","occupancy"]).sort_values("timestamp").reset_index(drop=True)

def demo_data(n=720,seed=42):
    r=np.random.default_rng(seed); t=pd.date_range("2026-01-01",periods=n,freq="h")
    h=t.hour.to_numpy(); wd=t.dayofweek.to_numpy()
    occ=np.where((h>=8)&(h<=18)&(wd<5),r.normal(72,13,n),r.normal(10,4,n)).clip(0,120)
    temp=26+4*np.sin((h-6)*np.pi/12)+r.normal(0,1,n)
    energy=(18+occ*.16+np.maximum(temp-24,0)*1.2+r.normal(0,2,n)).clip(4,None)
    for i in [45,130,300]:
        if i<n: energy[i]*=2.3
    return pd.DataFrame({"timestamp":t,"energy_kwh":energy.round(2),"occupancy":occ.round().astype(int),"temperature_c":temp.round(1),"security_events":r.poisson(.12,n),"facility_zone":r.choice(["Office A","Office B","Common Area"],n)})

def anomalies(d,contamination=.04):
    x=d[["energy_kwh","occupancy","temperature_c"]].fillna(0)
    out=d.copy()
    if len(d)<20: out["anomaly"]=(x.energy_kwh-x.energy_kwh.median()).abs()>3*((x.energy_kwh-x.energy_kwh.median()).abs().median() or 1)
    else: out["anomaly"]=IsolationForest(contamination=contamination,random_state=42).fit_predict(x)==-1
    return out

def features(d):
    t=pd.to_datetime(d.timestamp)
    return pd.DataFrame({"hour":t.dt.hour,"weekday":t.dt.dayofweek,"month":t.dt.month,"occupancy":d.occupancy,"temperature_c":d.temperature_c})

def forecast(d,horizon=24):
    if len(d)<30: raise ValueError("At least 30 rows needed for forecasting")
    x,y=features(d),d.energy_kwh.astype(float); split=int(len(d)*.8)
    m=RandomForestRegressor(n_estimators=100,random_state=42,min_samples_leaf=2).fit(x.iloc[:split],y.iloc[:split])
    p=m.predict(x.iloc[split:]); actual=y.iloc[split:]
    metrics={"MAE":mean_absolute_error(actual,p),"RMSE":np.sqrt(mean_squared_error(actual,p)),"R2":r2_score(actual,p) if len(actual)>1 else 0}
    m.fit(x,y)
    ts=pd.date_range(pd.to_datetime(d.timestamp.max())+pd.Timedelta(hours=1),periods=horizon,freq="h")
    recent=d.tail(24); profile=recent.assign(hour=pd.to_datetime(recent.timestamp).dt.hour).groupby("hour").occupancy.mean()
    f=pd.DataFrame({"timestamp":ts,"occupancy":[profile.get(z.hour,recent.occupancy.mean()) for z in ts],"temperature_c":recent.temperature_c.mean()})
    f["predicted_energy_kwh"]=m.predict(features(f)).clip(0)
    return f,metrics

def occupancy_forecast(d,horizon=24):
    r=d.tail(168).copy(); r["hour"]=pd.to_datetime(r.timestamp).dt.hour
    p=r.groupby("hour").occupancy.mean(); ts=pd.date_range(pd.to_datetime(d.timestamp.max())+pd.Timedelta(hours=1),periods=horizon,freq="h")
    return pd.DataFrame({"timestamp":ts,"predicted_occupancy":[p.get(z.hour,r.occupancy.mean()) for z in ts]})

def recommendations(d,tariff):
    avg=float(d.energy_kwh.mean()); peak=float(d.energy_kwh.quantile(.9)); rows=[]
    if peak>avg*1.25: rows.append({"priority":"High","recommendation":"Review peak-hour loads and stagger non-essential equipment.","basis":f"P90 {peak:.1f} kWh vs mean {avg:.1f} kWh","estimated_monthly_saving_inr":round((peak-avg)*30*.1*tariff,2)})
    if d.occupancy.mean()<25: rows.append({"priority":"Medium","recommendation":"Review HVAC and lighting schedules during low occupancy.","basis":f"Average occupancy {d.occupancy.mean():.0f}","estimated_monthly_saving_inr":round(avg*24*30*.04*tariff,2)})
    rows.append({"priority":"Medium","recommendation":"Validate sensor calibration and operating schedules.","basis":"Routine facility review","estimated_monthly_saving_inr":0})
    return pd.DataFrame(rows)
