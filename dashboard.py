
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Intelligence",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background-color: #111c30;
}
h1, h2, h3 {
    color: #f1f5f9 !important;
}
p, label {
    color: #cbd5e1;
}
.kpi {
    background: linear-gradient(135deg,#172b49,#1e3a5f);
    padding: 22px;
    border: 1px solid #29496c;
    border-radius: 14px;
    min-height: 125px;
}
.kpi-title {
    color: #a8bdd8;
    font-size: 14px;
}
.kpi-value {
    color: #ffffff;
    font-size: 28px;
    font-weight: 700;
    margin-top: 10px;
}
.subtitle {
    color: #94a3b8;
    font-size: 14px;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #29496c;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Load dataset
df = pd.read_csv(
    "Dataset/Final_Customer_Segmentation.csv",
    index_col=0
)

# Header
st.markdown(
    "<h1>Customer Intelligence Dashboard</h1>",
    unsafe_allow_html=True
)
st.markdown(
    '<p class="subtitle">Customer behaviour | RFM Analysis | '
    'K-Means Machine Learning</p>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
st.sidebar.title("📊 Navigation")
page = st.sidebar.radio(
    "Choose Dashboard Section",
    ["Overview", "Customer Segments", "Customer Data"]
)

st.sidebar.divider()
st.sidebar.subheader("Filters")

segments = st.sidebar.multiselect(
    "Customer Segment",
    df["CustomerSegment"].unique(),
    default=df["CustomerSegment"].unique()
)

filtered = df[df["CustomerSegment"].isin(segments)]

# Overview
if page == "Overview":

    st.subheader("Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("Total Customers", f"{len(filtered):,}"),
        ("Customer Segments", str(filtered["Cluster"].nunique())),
        ("Average Spending", f"{filtered['Monetary'].mean():,.2f}"),
        ("Average Frequency", f"{filtered['Frequency'].mean():.2f}")
    ]

    for col, (label, value) in zip([c1,c2,c3,c4], metrics):
        col.markdown(f"""
        <div class="kpi">
            <div class="kpi-title">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Customer Analytics")

    left, right = st.columns(2)

    with left:
        distribution = filtered["CustomerSegment"].value_counts().reset_index()
        distribution.columns = ["Segment", "Customers"]

        fig = px.pie(
            distribution,
            names="Segment",
            values="Customers",
            hole=0.55,
            title="Customer Distribution",
            color_discrete_sequence=["#38bdf8", "#818cf8"]
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        spending = filtered.groupby("CustomerSegment")["Monetary"].mean().reset_index()

        fig = px.bar(
            spending,
            x="CustomerSegment",
            y="Monetary",
            color="CustomerSegment",
            title="Average Customer Spending",
            color_discrete_sequence=["#38bdf8", "#818cf8"]
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Customer Behaviour")

    left, right = st.columns(2)

    with left:
        frequency = filtered.groupby("CustomerSegment")["Frequency"].mean().reset_index()
        fig = px.bar(
            frequency,
            x="CustomerSegment",
            y="Frequency",
            title="Average Purchase Frequency",
            color="CustomerSegment",
            color_discrete_sequence=["#38bdf8", "#818cf8"]
        )
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    with right:
        recency = filtered.groupby("CustomerSegment")["Recency"].mean().reset_index()
        fig = px.bar(
            recency,
            x="CustomerSegment",
            y="Recency",
            title="Average Days Since Last Purchase",
            color="CustomerSegment",
            color_discrete_sequence=["#38bdf8", "#818cf8"]
        )
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

# Customer segments
elif page == "Customer Segments":

    st.subheader("Customer Segment Analysis")

    summary = filtered.groupby("CustomerSegment").agg(
        Customers=("Cluster", "count"),
        Average_Recency=("Recency", "mean"),
        Average_Frequency=("Frequency", "mean"),
        Average_Spending=("Monetary", "mean")
    ).round(2)

    st.dataframe(summary, use_container_width=True)

    fig = px.scatter(
        filtered,
        x="Frequency",
        y="Monetary",
        color="CustomerSegment",
        size="Monetary",
        hover_data=["Recency"],
        title="Customer Spending vs Purchase Frequency",
        color_discrete_sequence=["#38bdf8", "#818cf8"]
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Cluster 0 represents occasional, lower-spending customers. "
        "Cluster 1 represents more frequent, higher-spending customers."
    )

# Customer data
elif page == "Customer Data":

    st.subheader("Customer Records")

    st.write(f"Showing {len(filtered):,} customers")

    st.dataframe(
        filtered.reset_index(),
        use_container_width=True,
        height=450
    )

    csv = filtered.to_csv(index=True).encode("utf-8")

    st.download_button(
        "Download Customer Data",
        data=csv,
        file_name="customer_segments.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "Customer Intelligence Dashboard | "
    "Python • Streamlit • Plotly • K-Means"
)
