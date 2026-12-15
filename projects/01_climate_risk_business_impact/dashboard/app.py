"""Climate Risk & Business Impact — executive decision dashboard."""
from __future__ import annotations
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import text
from shared.database import get_engine

st.set_page_config(page_title="Climate Risk | Executive View", page_icon="🌎", layout="wide")
st.title("🌎 Climate Risk & Business Impact")
st.caption("Executive view · Real Open-Meteo weather history; synthetic business exposure and financial scenarios. Not an actuarial loss model.")

@st.cache_data(ttl=300)
def load(query: str) -> pd.DataFrame:
    return pd.read_sql(text(query), get_engine())

try:
    locations = load("SELECT * FROM climate_risk.locations ORDER BY name")
    risk = load("""SELECT r.*, l.name, l.lat, l.lon, l.industry, l.asset_value_usd
                   FROM climate_risk.risk_scores r JOIN climate_risk.locations l ON l.location_id=r.location_id
                   ORDER BY r.location_id, r.year""")
    impact = load("""SELECT f.*, l.name, l.industry FROM climate_risk.scenario_financial_impact f
                     JOIN climate_risk.locations l ON l.location_id=f.location_id""")
except Exception as exc:
    st.error(f"Could not connect to analytics database: {exc}")
    st.stop()
if locations.empty or risk.empty:
    st.warning("No climate data. Run the climate pipeline, then refresh.")
    st.stop()

selected = st.multiselect("Locations in scope", locations["name"].tolist(), default=locations["name"].tolist())
if not selected:
    st.info("Select at least one location.")
    st.stop()
risk_f = risk[risk["name"].isin(selected)].copy()
impact_f = impact[impact["name"].isin(selected)].copy()
year = int(risk_f["year"].max())
latest = risk_f[risk_f["year"] == year].sort_values("risk_score", ascending=False)
scenario = st.selectbox("Illustrative financial scenario", ["moderate", "severe", "mild"])
impact_latest = impact_f[(impact_f["year"] == year) & (impact_f["scenario"] == scenario)].sort_values("estimated_impact_usd", ascending=False)
top = latest.iloc[0]
avg = float(latest["risk_score"].mean())
total_impact = float(impact_latest["estimated_impact_usd"].sum()) if not impact_latest.empty else 0
elevated = int((latest["risk_score"] >= 60).sum())

st.subheader("Executive readout")
st.markdown(f"**{elevated} of {len(latest)} locations** have a heuristic risk score of 60 or above in {year}. **{top['name']}** ranks highest at **{top['risk_score']:.1f}/100**. The selected portfolio's {scenario}-scenario modeled exposure is **\${total_impact:,.0f}**.")
st.caption(f"Latest available year: {year}. The current year may be partial, so do not compare it directly with full prior years. Risk bands are triage labels, not actuarial classifications.")
a,b,c,d=st.columns(4)
a.metric("Average risk score",f"{avg:.1f}/100")
b.metric("Highest-risk location",f"{top['risk_score']:.1f}/100",str(top["name"]))
c.metric(f"Modeled exposure · {scenario}",f"\${total_impact:,.0f}")
d.metric("Locations ≥ 60 risk",f"{elevated}/{len(latest)}")

left,right=st.columns((1.25,1))
with left:
    st.subheader("Risk concentration by location")
    fig=px.bar(latest.sort_values("risk_score"),x="risk_score",y="name",orientation="h",color="risk_score",color_continuous_scale="OrRd",labels={"risk_score":"Heuristic risk score","name":"Location"})
    fig.update_layout(coloraxis_showscale=False,yaxis_title=None,xaxis_range=[0,100])
    st.plotly_chart(fig,use_container_width=True)
with right:
    st.subheader(f"Modeled impact · {scenario}")
    if impact_latest.empty: st.info("No impact rows for this selection.")
    else:
        fig=px.bar(impact_latest.sort_values("estimated_impact_usd"),x="estimated_impact_usd",y="name",orientation="h",color="industry",labels={"estimated_impact_usd":"Estimated impact (USD)","name":"Location"})
        fig.update_layout(yaxis_title=None)
        st.plotly_chart(fig,use_container_width=True)

st.subheader("Risk trajectory")
fig=px.line(risk_f,x="year",y="risk_score",color="name",markers=True,labels={"risk_score":"Heuristic risk score","year":"Year","name":"Location"})
fig.update_yaxes(range=[0,100])
st.plotly_chart(fig,use_container_width=True)

st.subheader("Recommended management actions")
for _,row in latest.head(3).iterrows():
    score=float(row["risk_score"])
    action=("Prioritise a site-level resilience review and validate critical asset protection." if score>=60 else "Review local heat and heavy-rain exposure; confirm continuity and maintenance plans." if score>=30 else "Maintain routine monitoring and refresh the exposure assessment as new observations arrive.")
    st.markdown(f"- **{row['name']} · {score:.1f}/100:** {action}")
st.caption("Recommendations are prioritisation prompts based on a transparent heuristic. Validate site conditions and actual insured values before decisions.")

with st.expander("Location-level detail"):
    detail=latest[["name","industry","year","risk_score","extreme_heat_days","heavy_precip_days","temp_anomaly_c"]].copy()
    detail.columns=["Location","Industry","Year","Risk score","Extreme-heat days","Heavy-precipitation days","Temperature anomaly (°C)"]
    st.dataframe(detail.round(2),use_container_width=True,hide_index=True)
with st.expander("Methodology & limitations"):
    st.markdown("- Real climate observations are sourced from Open-Meteo; industry, revenue and asset values are synthetic.\n- Risk score = heat days × 1.5 + heavy-precipitation days × 2 + positive temperature anomaly × 10, capped at 100.\n- Temperature anomaly uses each location's earliest year in this short dataset, not a 30-year normal.\n- Scenario multipliers are illustrative: mild 2%, moderate 5%, severe 12% of risk-weighted asset value.\n- Not a validated catastrophe, actuarial or insurance loss model. The latest year may be partial.")
