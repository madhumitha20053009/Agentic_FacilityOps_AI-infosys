from facilityops.core import anomalies,recommendations
class FacilityOrchestrator:
    def run(self,d,tariff):
        a=anomalies(d); rec=recommendations(d,tariff)
        return [
        {"agent":"Energy Monitoring Agent","status":"Attention" if a.anomaly.sum() else "Normal","summary":f"{int(a.anomaly.sum())} unusual energy records","details":{"average_kwh":round(d.energy_kwh.mean(),2),"peak_kwh":round(d.energy_kwh.max(),2)}},
        {"agent":"Occupancy Agent","status":"Informational","summary":f"Average occupancy {d.occupancy.mean():.0f}","details":{"maximum":int(d.occupancy.max()),"low_occupancy_hours":int((d.occupancy<15).sum())}},
        {"agent":"Security Agent","status":"Review" if d.security_events.sum() else "Normal","summary":f"{int(d.security_events.sum())} event records for human review","details":{"note":"Counts do not establish wrongdoing."}},
        {"agent":"Cost Optimization Agent","status":"Recommendations available","summary":f"{len(rec)} recommendations; estimated ₹{rec.estimated_monthly_saving_inr.sum():,.0f}/month","details":{"recommendations":rec.to_dict("records")}}
        ]
