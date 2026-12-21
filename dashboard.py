
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "sales_data.csv"
st.set_page_config(page_title="Sales Intelligence Dashboard", page_icon="📊", layout="wide")
st.markdown("<style>.stApp{background:#f4f7fb}[data-testid='stMetric']{background:white;padding:16px;border-radius:12px;border:1px solid #e4eaf2}h1{color:#14213d}</style>", unsafe_allow_html=True)
@st.cache_data
def load_data():
    d=pd.read_csv(DATA); d["Date"]=pd.to_datetime(d["Date"],errors="coerce")
    for c in ["Quantity","Price","Total_Sales"]: d[c]=pd.to_numeric(d[c],errors="coerce")
    d=d.dropna(subset=["Date","Product","Quantity","Price","Total_Sales","Region"])
    d["Month"]=d["Date"].dt.to_period("M").astype(str); return d
df=load_data()
st.title("📊 Sales Intelligence Dashboard")
st.caption("Interactive analysis of sales trends, customers, regions and products")
with st.sidebar:
    st.header("Dashboard Filters")
    products=st.multiselect("Product",sorted(df.Product.unique()),default=sorted(df.Product.unique()))
    regions=st.multiselect("Region",sorted(df.Region.unique()),default=sorted(df.Region.unique()))
    dates=st.date_input("Date range",value=(df.Date.min().date(),df.Date.max().date()))
f=df[df.Product.isin(products)&df.Region.isin(regions)]
if isinstance(dates,tuple) and len(dates)==2: f=f[(f.Date.dt.date>=dates[0])&(f.Date.dt.date<=dates[1])]
if f.empty: st.warning("No records match selected filters."); st.stop()
rev=f.Total_Sales.sum(); units=f.Quantity.sum(); cust=f.Customer_ID.nunique(); avg=f.Total_Sales.mean()
a,b,c,d=st.columns(4); a.metric("Total Revenue",f"₹{rev:,.2f}"); b.metric("Units Sold",f"{units:,.0f}"); c.metric("Unique Customers",f"{cust:,}"); d.metric("Average Sale",f"₹{avg:,.2f}")
monthly=f.groupby("Month",as_index=False).Total_Sales.sum()
product=f.groupby("Product",as_index=False).Total_Sales.sum().sort_values("Total_Sales",ascending=False)
region=f.groupby("Region",as_index=False).Total_Sales.sum()
customer=f.groupby("Customer_ID",as_index=False).Total_Sales.sum()
l,r=st.columns(2)
with l: st.plotly_chart(px.line(monthly,x="Month",y="Total_Sales",markers=True,title="Monthly Sales Trend",template="plotly_white"),use_container_width=True)
with r: st.plotly_chart(px.bar(product,x="Product",y="Total_Sales",color="Product",title="Product Performance",template="plotly_white"),use_container_width=True)
l,r=st.columns(2)
with l: st.plotly_chart(px.pie(region,names="Region",values="Total_Sales",hole=.45,title="Regional Contribution"),use_container_width=True)
with r: st.plotly_chart(px.histogram(customer,x="Total_Sales",nbins=15,title="Customer Revenue Distribution",template="plotly_white"),use_container_width=True)
l,r=st.columns(2)
with l: st.plotly_chart(px.box(f,x="Region",y="Total_Sales",color="Region",title="Sales Distribution by Region"),use_container_width=True)
with r: st.plotly_chart(px.scatter(f,x="Quantity",y="Total_Sales",color="Product",size="Price",hover_data=["Customer_ID","Region","Date"],title="Quantity vs Revenue"),use_container_width=True)
st.subheader("Filtered Transaction Details"); st.dataframe(f.sort_values("Date",ascending=False),use_container_width=True)
st.download_button("Download filtered data",f.to_csv(index=False).encode(),file_name="filtered_sales_data.csv",mime="text/csv")
