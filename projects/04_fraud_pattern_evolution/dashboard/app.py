"""Fraud Pattern Evolution Tracker — executive risk operations dashboard."""
from __future__ import annotations
import os, sys
sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..","..")))
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import text
from shared.database import get_engine

st.set_page_config(page_title="Fraud Pattern | Executive View",page_icon="🕸️",layout="wide")
st.title("🕸️ Fraud Pattern Evolution Tracker")
st.caption("Executive monitoring view · 100% synthetic transactions, injected fraud rings and generated ground truth. No real customer or payment data.")

@st.cache_data(ttl=300)
def load(query: str) -> pd.DataFrame:
    return pd.read_sql(text(query),get_engine())
try:
    trends=load("SELECT * FROM fraud_pattern.fraud_trends ORDER BY month")
    evaluation=load("SELECT * FROM fraud_pattern.model_evaluation")
    alerts=load("SELECT a.*,t.amount,t.merchant_category FROM fraud_pattern.alerts a JOIN fraud_pattern.transactions t ON t.transaction_id=a.transaction_id ORDER BY a.created_at DESC LIMIT 500")
    graph=load("SELECT * FROM fraud_pattern.graph_metrics WHERE is_ring_candidate ORDER BY component_size DESC")
except Exception as exc:
    st.error(f"Could not connect to analytics database: {exc}")
    st.stop()
if trends.empty:
    st.warning("No fraud trend data. Run the fraud pipeline, then refresh.")
    st.stop()
latest=trends.iloc[-1]
ev=evaluation.iloc[0] if not evaluation.empty else None
rate=float(latest["fraud_rate"])
fraud_amount=float(latest["fraud_amount"]) if "fraud_amount" in latest else 0
alert_count=len(alerts)
high=int(alerts["severity"].astype(str).str.lower().isin(["high","critical"]).sum()) if not alerts.empty else 0
ring_accounts=int(graph["account_id"].nunique()) if not graph.empty else 0

st.subheader("Executive readout")
if ev is not None:
    precision,recall=float(ev["precision"]),float(ev["recall"])
    st.markdown(f"The latest month shows a **{rate:.2%} synthetic fraud rate** and **\${fraud_amount:,.0f}** in labelled fraudulent transaction value. The anomaly detector has **{recall:.0%} recall** and **{precision:.0%} precision** at the evaluated threshold. Treat flagged activity as a human-review signal, not an automated decision.")
else:
    st.markdown(f"The latest month shows a **{rate:.2%} synthetic fraud rate**. Model evaluation metrics are not available.")
st.caption("Monthly fraud value is generated ground truth. The recent-alert table is capped at 500 records, not a complete case-management queue.")
a,b,c,d=st.columns(4)
a.metric("Latest-month fraud rate",f"{rate:.2%}")
b.metric("Fraudulent transaction value",f"\${fraud_amount:,.0f}")
c.metric("Model recall",f"{float(ev['recall']):.2f}" if ev is not None else "N/A")
d.metric("Model precision",f"{float(ev['precision']):.2f}" if ev is not None else "N/A")

left,right=st.columns((1.25,1))
with left:
    st.subheader("Fraud-rate trend")
    fig=px.line(trends,x="month",y="fraud_rate",markers=True,labels={"month":"Month","fraud_rate":"Fraud rate"})
    fig.update_yaxes(tickformat=".1%")
    st.plotly_chart(fig,use_container_width=True)
with right:
    st.subheader("Transaction value")
    cols=[c for c in ["total_amount","fraud_amount"] if c in trends.columns]
    if cols:
        fig=px.bar(trends,x="month",y=cols,barmode="group",labels={"month":"Month","value":"Transaction value (USD)","variable":"Value type"})
        st.plotly_chart(fig,use_container_width=True)

st.subheader("Detection quality & review workload")
if ev is not None:
    a,b,c,d=st.columns(4)
    a.metric("F1 score",f"{float(ev['f1']):.2f}")
    b.metric("ROC-AUC",f"{float(ev['roc_auc']):.2f}")
    c.metric("Recent alerts shown",f"{alert_count:,}")
    d.metric("High / critical alerts shown",f"{high:,}")
else:
    st.info("Model evaluation has not been populated.")

st.subheader("Recommended risk-operations actions")
actions=[]
if ev is not None and float(ev["precision"])<.25:
    actions.append("**Control false-positive workload:** precision is low at the current threshold. Tune the alert threshold on a labelled validation sample and against investigator capacity before deployment.")
if ev is not None and float(ev["recall"])<.7:
    actions.append("**Review missed-fraud coverage:** examine false negatives and test whether additional behavioural or network signals improve coverage.")
if high:
    actions.append(f"**Prioritise linked high-severity alerts:** {high} high/critical alerts appear in the latest 500-row extract. Human investigators should validate evidence and document outcomes.")
if ring_accounts:
    actions.append(f"**Investigate network clusters:** {ring_accounts} accounts appear in connected-account ring candidates. Confirm shared-device/IP context before escalation.")
if not actions:
    actions.append("Maintain threshold monitoring, review sampled alerts and validate performance on an independently labelled dataset.")
for action in actions: st.markdown(f"- {action}")

st.subheader("Connected-account clusters")
if not graph.empty:
    view=graph[["account_id","component_id","component_size","degree"]].copy()
    view.columns=["Account","Cluster ID","Cluster size","Connections"]
    st.dataframe(view.head(20),use_container_width=True,hide_index=True)
else: st.info("No multi-account ring candidates returned by graph analysis.")

st.subheader("Explainable alert queue")
if not alerts.empty:
    severities=sorted(alerts["severity"].dropna().astype(str).unique().tolist())
    selected=st.multiselect("Filter severity",severities,default=severities)
    filtered=alerts[alerts["severity"].astype(str).isin(selected)]
    st.dataframe(filtered[["transaction_id","account_id","reason","severity","amount","merchant_category"]].rename(columns={"transaction_id":"Transaction","account_id":"Account","reason":"Alert reason","severity":"Severity","amount":"Amount (USD)","merchant_category":"Merchant category"}),use_container_width=True,hide_index=True)
else: st.info("No alert rows are available.")

with st.expander("Methodology & limitations"):
    st.markdown("- Data is 100% synthetic, with injected fraud rings and generated ground truth.\n- Isolation Forest is unsupervised and does not use the fraud label during training.\n- Precision, recall, F1 and ROC-AUC are evaluated against the synthetic fraud label.\n- Alerts combine anomaly signals with shared-device/IP graph evidence; shared infrastructure is not proof of fraud.\n- Low precision means many flagged transactions may be legitimate and require human review.\n- Results do not establish performance on real financial-institution transactions.")
