import streamlit as st
import plotly.express as px
from analysis import load_data, calculate_kpis, monthly_sales, category_performance, top_products

st.set_page_config(page_title="Retail Sales Insights",page_icon="📊",layout="wide")
st.title("📊 Retail Sales & Customer Insights")
st.caption("Data Science portfolio project | Python • Pandas • SQL • Streamlit")
df=load_data()
min_date,max_date=df.order_date.min().date(),df.order_date.max().date()
with st.sidebar:
    st.header("Dashboard Filters")
    date_range=st.date_input("Order date range",value=(min_date,max_date),min_value=min_date,max_value=max_date)
    city=st.selectbox("City",["All"]+sorted(df.city.unique().tolist()))
    category=st.selectbox("Category",["All"]+sorted(df.category.unique().tolist()))
filtered=df.copy()
if isinstance(date_range,tuple) and len(date_range)==2:
    filtered=filtered[filtered.order_date.dt.date.between(date_range[0],date_range[1])]
if city!="All": filtered=filtered[filtered.city==city]
if category!="All": filtered=filtered[filtered.category==category]
if filtered.empty:
    st.warning("No records match these filters.")
    st.stop()
k=calculate_kpis(filtered)
cols=st.columns(5)
for col,(label,value) in zip(cols,[
    ("Revenue",f"₹{k['total_revenue']:,.0f}"),("Profit",f"₹{k['total_profit']:,.0f}"),
    ("Orders",f"{k['total_orders']:,}"),("Customers",f"{k['unique_customers']:,}"),
    ("Avg. order value",f"₹{k['average_order_value']:,.0f}")]):
    col.metric(label,value)
left,right=st.columns(2)
with left:
    st.subheader("Monthly Revenue")
    st.plotly_chart(px.line(monthly_sales(filtered),x="order_date",y="revenue",markers=True),use_container_width=True)
with right:
    st.subheader("Revenue by Category")
    st.plotly_chart(px.bar(category_performance(filtered),x="category",y="revenue",color="category"),use_container_width=True)
left,right=st.columns(2)
with left:
    st.subheader("Top 10 Products")
    st.plotly_chart(px.bar(top_products(filtered),x="revenue",y="product",orientation="h"),use_container_width=True)
with right:
    st.subheader("Customer Segments")
    seg=filtered.groupby("customer_segment",as_index=False).revenue.sum()
    st.plotly_chart(px.pie(seg,names="customer_segment",values="revenue",hole=.4),use_container_width=True)
st.subheader("Filtered Sales Data")
st.dataframe(filtered.sort_values("order_date",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download filtered data",filtered.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_retail_sales.csv",mime="text/csv")
