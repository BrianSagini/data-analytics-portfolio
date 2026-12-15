"""AI Hiring Bias Detector — executive fairness-audit dashboard."""
from __future__ import annotations
import os, sys
sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..","..")))
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import text
from shared.database import get_engine

st.set_page_config(page_title="Hiring Fairness | Executive Audit",page_icon="⚖️",layout="wide")
st.title("⚖️ AI Hiring Bias Detector")
st.warning("Synthetic-data fairness audit only. Disparities are deliberately injected for demonstration. This dashboard does not assess real people, decide who should be hired, or make legal findings.",icon="⚠️")

@st.cache_data(ttl=300)
def load(query: str) -> pd.DataFrame:
    return pd.read_sql(text(query),get_engine())
try:
    metrics=load("SELECT * FROM hiring_bias.fairness_metrics ORDER BY group_attribute,stage")
    coefs=load("SELECT * FROM hiring_bias.audit_model_coefficients ORDER BY coef_mean DESC")
    candidates=load("SELECT gender,ethnicity,reached_screen,reached_interview,reached_offer,reached_hire FROM hiring_bias.candidates")
except Exception as exc:
    st.error(f"Could not connect to analytics database: {exc}")
    st.stop()
if metrics.empty or candidates.empty:
    st.warning("No audit data. Run the hiring pipeline, then refresh.")
    st.stop()
order=["screen","interview","offer","hire"]
labels={"screen":"Screened","interview":"Interviewed","offer":"Offered","hire":"Hired"}
metrics["stage"]=pd.Categorical(metrics["stage"],categories=order,ordered=True)
metrics=metrics.sort_values("stage")
attribute=st.radio("Protected attribute view",["gender","ethnicity"],horizontal=True)
audit=metrics[metrics["group_attribute"]==attribute].copy()
if audit.empty:
    st.info("No metrics for this attribute.")
    st.stop()
below=audit[audit["adverse_impact_ratio"]<0.8].copy()
worst=audit.loc[audit["adverse_impact_ratio"].idxmin()]
lowest=float(worst["adverse_impact_ratio"])
applications=len(candidates)
screened=int(candidates["reached_screen"].sum())
interviewed=int(candidates["reached_interview"].sum())
offered=int(candidates["reached_offer"].sum())
hired=int(candidates["reached_hire"].sum())
conversion=hired/applications if applications else 0

st.subheader("Executive audit readout")
if len(below):
    st.markdown(f"**{len(below)} group-stage comparisons** in the {attribute} view fall below the 0.80 adverse-impact screening reference. The lowest ratio is **{lowest:.2f}** for **{worst['group_value']}** at **{worst['stage']}**. Prioritise a structured review of that stage's criteria, assessment consistency and decision records.")
else:
    st.markdown(f"No {attribute} group-stage comparison falls below the 0.80 screening reference in this synthetic run. Continue monitoring; a ratio above the reference is not proof of fairness.")
st.caption("The 4/5ths rule is a statistical screening heuristic, not a legal determination. Group labels are synthetic placeholders and disparities were deliberately injected.")
a,b,c,d=st.columns(4)
a.metric("Synthetic applications",f"{applications:,}")
b.metric("Reached hire",f"{hired:,}",f"{conversion:.1%} of applicants")
c.metric("Comparisons below 0.80",str(len(below)))
d.metric("Lowest adverse-impact ratio",f"{lowest:.2f}",f"{worst['group_value']} · {worst['stage']}")

left,right=st.columns((1.1,1))
with left:
    st.subheader("Candidate progression")
    funnel=pd.DataFrame({"Stage":["Applied","Screened","Interviewed","Offered","Hired"],"Candidates":[applications,screened,interviewed,offered,hired]})
    fig=px.funnel(funnel,x="Candidates",y="Stage")
    st.plotly_chart(fig,use_container_width=True)
with right:
    st.subheader("Comparisons below 0.80 reference")
    if below.empty: st.info("No group-stage ratios below 0.80 for this attribute.")
    else:
        plot=below.copy()
        plot["stage_label"]=plot["stage"].astype(str).map(labels)
        fig=px.bar(plot.sort_values("adverse_impact_ratio"),x="adverse_impact_ratio",y="group_value",color="stage_label",orientation="h",barmode="group",labels={"adverse_impact_ratio":"Adverse-impact ratio","group_value":"Group","stage_label":"Stage"})
        fig.add_vline(x=.8,line_dash="dash",line_color="red",annotation_text="0.80 reference")
        fig.update_layout(yaxis_title=None)
        st.plotly_chart(fig,use_container_width=True)

st.subheader("Selection rates by stage")
fig=px.bar(audit,x="stage",y="selection_rate",color="group_value",barmode="group",labels={"selection_rate":"Selection rate","stage":"Funnel stage","group_value":"Group"})
st.plotly_chart(fig,use_container_width=True)

st.subheader("Recommended audit actions")
if not below.empty:
    for _,row in below.sort_values("adverse_impact_ratio").head(5).iterrows():
        st.markdown(f"- **Review {row['stage']} · {row['group_value']} (ratio {row['adverse_impact_ratio']:.2f}):** inspect job-related criteria, assessment rubrics, interviewer calibration and decision records; confirm eligible populations and sample sizes are comparable.")
else:
    st.markdown("- **Maintain monitoring:** repeat the analysis across hiring cycles and review selection rates, sample sizes and process changes.")
st.markdown("- **Governance:** HR and legal stakeholders should review any real-world signal before conclusions or changes to individual decisions.")

with st.expander("Full group-stage audit table"):
    detail=audit[["stage","group_value","total_at_risk","passed","selection_rate","adverse_impact_ratio"]].copy()
    detail["stage"]=detail["stage"].astype(str).map(labels)
    detail.columns=["Stage","Group","Eligible at stage","Passed stage","Selection rate","Adverse-impact ratio"]
    st.dataframe(detail.round(3),use_container_width=True,hide_index=True)
with st.expander("Interpretable model associations (not a hiring score)"):
    st.caption("Logistic-regression coefficients and bootstrap intervals describe associations with the synthetic outcome. They are not causal effects and must never score or rank candidates.")
    if not coefs.empty:
        fig=px.bar(coefs.sort_values("coef_mean"),x="coef_mean",y="feature",orientation="h",error_x=coefs["coef_ci_high"]-coefs["coef_mean"],error_x_minus=coefs["coef_mean"]-coefs["coef_ci_low"],labels={"coef_mean":"Standardized coefficient","feature":"Feature"})
        fig.add_vline(x=0,line_dash="dash",line_color="gray")
        st.plotly_chart(fig,use_container_width=True)
with st.expander("Methodology & ethical constraints"):
    st.markdown("- Data is 100% synthetic; group disparities are deliberately injected.\n- Selection rate = passed / eligible-at-risk at each stage.\n- Adverse-impact ratio = group selection rate / highest group selection rate for that attribute and stage.\n- Below 0.80 is a screening signal only, not a legal finding.\n- The audit model is for interpretation only; it never scores or ranks applicants.")
