"""Dark Store Intelligence — executive operating dashboard."""
from __future__ import annotations
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import text
from shared.database import get_engine

st.set_page_config(page_title="Dark Store | Executive View",page_icon="📦",layout="wide")
st.title("📦 Dark Store Intelligence")
st.caption("Executive operating view · Real UCI Online Retail II order data; synthetic store allocation, inventory simulation and cost assumptions.")

@st.cache_data(ttl=300)
def load(query: str) -> pd.DataFrame:
    return pd.read_sql(text(query),get_engine())
try:
    stores=load("SELECT * FROM dark_store.stores ORDER BY name")
    daily=load("SELECT * FROM dark_store.store_daily_metrics ORDER BY metric_date")
    inventory=load("SELECT ia.*,s.name FROM dark_store.inventory_analysis ia JOIN dark_store.stores s ON s.store_id=ia.store_id")
    profitability=load("SELECT p.*,s.name FROM dark_store.store_profitability p JOIN dark_store.stores s ON s.store_id=p.store_id ORDER BY month")
    correlation=load("SELECT c.*,sa.name AS name_a,sb.name AS name_b FROM dark_store.cross_store_correlation c JOIN dark_store.stores sa ON sa.store_id=c.store_id_a JOIN dark_store.stores sb ON sb.store_id=c.store_id_b")
except Exception as exc:
    st.error(f"Could not connect to analytics database: {exc}")
    st.stop()
if stores.empty or daily.empty:
    st.warning("No operating data. Run the dark-store pipeline, then refresh.")
    st.stop()
daily=daily.merge(stores[["store_id","name"]],on="store_id",how="left")
selected=st.multiselect("Stores in scope",stores["name"].tolist(),default=stores["name"].tolist())
if not selected:
    st.info("Select at least one store.")
    st.stop()
df=daily[daily["name"].isin(selected)].copy()
inv=inventory[inventory["name"].isin(selected)].copy()
prof=profitability[profitability["name"].isin(selected)].copy()
df["metric_date"]=pd.to_datetime(df["metric_date"])
revenue=float(df["revenue"].sum())
orders=int(df["orders_count"].sum())
aov=revenue/orders if orders else 0
month=prof["month"].max() if not prof.empty else None
pm=prof[prof["month"]==month].copy() if month is not None else pd.DataFrame()
profit=float(pm["profit_estimate"].sum()) if not pm.empty else 0
negative=int((pm["profit_estimate"]<0).sum()) if not pm.empty else 0
inv_summary=inv.groupby("name").agg(avg_days_of_supply=("days_of_supply","mean"),restock_proxy_events=("stockout_days","sum"),avg_turnover=("turnover_ratio","mean")).reset_index()

st.subheader("Executive readout")
story=f"The selected network generated **\${revenue:,.0f}** across **{orders:,} orders** (average order value **\${aov:,.2f}**)."
if month is not None: story+=f" In the latest modeled month (**{month}**), estimated network profit is **\${profit:,.0f}**, with **{negative} of {len(pm)} stores** showing a negative estimate."
st.markdown(story)
st.caption("Revenue and orders reflect source transactions assigned to illustrative stores. Profitability, inventory and stockout indicators depend on synthetic assumptions.")
a,b,c,d=st.columns(4)
a.metric("Revenue in dataset",f"\${revenue:,.0f}")
b.metric("Orders",f"{orders:,}")
c.metric("Average order value",f"\${aov:,.2f}")
d.metric("Estimated profit · latest month",f"\${profit:,.0f}" if month is not None else "N/A")

left,right=st.columns((1.3,1))
with left:
    st.subheader("Weekly demand trend")
    weekly=df.set_index("metric_date").groupby("name").resample("W")["revenue"].sum().reset_index()
    fig=px.line(weekly,x="metric_date",y="revenue",color="name",labels={"metric_date":"Week","revenue":"Revenue (USD)","name":"Store"})
    st.plotly_chart(fig,use_container_width=True)
with right:
    st.subheader("Latest monthly profitability")
    if pm.empty: st.info("No monthly profitability rows.")
    else:
        fig=px.bar(pm.sort_values("profit_estimate"),x="profit_estimate",y="name",orientation="h",color="profit_estimate",color_continuous_scale="RdYlGn",labels={"profit_estimate":"Estimated profit (USD)","name":"Store"})
        fig.add_vline(x=0,line_dash="dash",line_color="gray")
        fig.update_layout(coloraxis_showscale=False,yaxis_title=None)
        st.plotly_chart(fig,use_container_width=True)

st.subheader("Inventory health")
if not inv_summary.empty:
    x,y=st.columns((1,1.2))
    x.metric("Average days of supply",f"{inv['days_of_supply'].mean():.1f}")
    x.metric("Restock-trigger proxy events",f"{int(inv['stockout_days'].sum()):,}")
    x.caption("Same-day restocking makes this a proxy, not observed stockout or lost-sales data.")
    fig=px.bar(inv_summary.sort_values("avg_days_of_supply"),x="avg_days_of_supply",y="name",orientation="h",color="avg_days_of_supply",color_continuous_scale="RdYlGn",labels={"avg_days_of_supply":"Average days of supply","name":"Store"})
    fig.update_layout(coloraxis_showscale=False,yaxis_title=None)
    y.plotly_chart(fig,use_container_width=True)

st.subheader("Recommended operating actions")
if not inv_summary.empty:
    row=inv_summary.sort_values("avg_days_of_supply").iloc[0]
    st.markdown(f"- **Inventory review — {row['name']}:** lowest average modeled cover is **{row['avg_days_of_supply']:.1f} days**. Validate demand and replenishment settings before adjusting safety stock.")
if negative:
    names=", ".join(pm.loc[pm["profit_estimate"]<0,"name"].astype(str).tolist())
    st.markdown(f"- **Unit-economics review — {names}:** estimated profit is negative under illustrative COGS and opex assumptions. Validate costs against actual P&L before action.")
if not inv_summary.empty and int(inv["stockout_days"].sum())>0:
    st.markdown("- **Replenishment validation:** review products with frequent restock-trigger proxy events; the simulation cannot measure real lost sales or supplier lead-time risk.")
if inv_summary.empty and not negative:
    st.markdown("- Continue monitoring weekly demand and validate modeled assumptions against actual operational data.")

with st.expander("Product-level inventory exceptions"):
    worst=inv.sort_values("stockout_days",ascending=False).head(15)
    st.dataframe(worst[["name","stock_code","avg_daily_demand","days_of_supply","stockout_days","turnover_ratio"]].rename(columns={"name":"Store","stock_code":"Product","avg_daily_demand":"Avg daily demand","days_of_supply":"Days of supply","stockout_days":"Restock-trigger proxy days","turnover_ratio":"Annualized turnover ratio"}).round(2),use_container_width=True,hide_index=True)
with st.expander("Store-level monthly detail"):
    if not pm.empty:
        st.dataframe(pm[["name","revenue","cogs_estimate","opex_estimate","profit_estimate","roi_pct"]].rename(columns={"name":"Store","revenue":"Revenue","cogs_estimate":"COGS estimate","opex_estimate":"Opex estimate","profit_estimate":"Profit estimate","roi_pct":"ROI %"}).round(2),use_container_width=True,hide_index=True)
with st.expander("Cross-store correlation (not cannibalization)"):
    st.dataframe(correlation[["name_a","name_b","weekly_revenue_correlation"]].rename(columns={"name_a":"Store A","name_b":"Store B","weekly_revenue_correlation":"Weekly revenue correlation"}).round(3),use_container_width=True,hide_index=True)
    st.caption("Correlation may reflect shared seasonality. Store assignments do not overlap; this is not evidence of demand shifting between stores.")
with st.expander("Methodology & limitations"):
    st.markdown("- Source orders and revenue come from UCI Online Retail II; store assignments and metadata are synthetic.\n- Inventory is a top-150-product simulation with same-day restocking; stockout counts are proxy events.\n- Profitability assumes COGS = 42% of revenue and opex = $4/sqft/month, not actual retailer P&L values.\n- Store revenue correlation is not a cannibalization or catchment-area analysis.")
