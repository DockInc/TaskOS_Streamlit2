import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="TaskOS Business Model", layout="wide")

# Sidebar Navigation
st.sidebar.title("TaskOS™ Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Overview", "Market Problem", "Solution Architecture", "Revenue Model", "Growth & Expansion", "Financial Projections"]
)

# ----------------------- PAGE 1: OVERVIEW -----------------------
if page == "Overview":
    st.title("TaskOS™: The Intelligent Work Universe for Real Estate")
    st.markdown("Where every property becomes a self-operating, income-generating ecosystem.")

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("""
        ### Vision  
        Every property is a living, intelligent asset that manages itself — powered by AI, automation, and workforce decentralization.
        
        ### Mission  
        To transform real estate operations from reactive to predictive — creating efficiency, transparency, and shared value across every stakeholder.
        """)
    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/6881/6881365.png", width=200)

# ----------------------- PAGE 2: MARKET PROBLEM -----------------------
elif page == "Market Problem":
    st.header("The Problem")
    st.markdown("""
    - Property management today is fragmented and reactive.  
    - Manual oversight leads to inefficiency and tenant dissatisfaction.  
    - Data remains siloed across outdated systems.  
    """)

    data = {'Problems': ['Reactive Maintenance', 'Manual Oversight', 'Multiple Vendors', 'Siloed Data'],
            'Impact': [60, 50, 70, 80]}
    df = pd.DataFrame(data)
    fig = px.bar(df, x='Problems', y='Impact', title='Impact of Property Management Inefficiencies',
                 color='Impact', color_continuous_scale='Reds')
    st.plotly_chart(fig, use_container_width=True)

# ----------------------- PAGE 3: SOLUTION ARCHITECTURE -----------------------
elif page == "Solution Architecture":
    st.header("The TaskOS™ Solution")
    st.markdown("""
    TaskOS automates operations through an intelligent task ecosystem that connects assets, workforce, and data in real time.
    """)

    modules = {
        "Facility OS": "Predictive maintenance for HVAC, lighting, and infrastructure.",
        "Tenant OS": "Resident and guest engagement through automation.",
        "Field OS": "Audits, enforcement, and field data collection.",
        "Marketing OS": "Brand activation, listings, and media workflows."
    }

    st.markdown("### Core Modules")
    for module, desc in modules.items():
        st.markdown(f"**{module}** — {desc}")

    st.subheader("Architecture Diagram")
    arch_data = pd.DataFrame({
        'Layer': ['Property Asset', 'Task Engine', 'AI & Geo Intelligence', 'Workforce Pool', 'Wallet & Analytics'],
        'Connectivity': [5, 4, 3, 2, 1]
    })
    fig_arch = px.funnel(arch_data, x='Connectivity', y='Layer', title='TaskOS System Flow')
    st.plotly_chart(fig_arch, use_container_width=True)

# ----------------------- PAGE 4: REVENUE MODEL -----------------------
elif page == "Revenue Model":
    st.header("Revenue Engine Simulation")

    st.markdown("Adjust the variables below to visualize TaskOS’s revenue potential:")

    col1, col2, col3, col4 = st.columns(4)
    properties = col1.number_input("Properties Managed", 100, 10000, 1000, 100)
    tasks_per_property = col2.number_input("Tasks per Property per Month", 10, 300, 40, 10)
    avg_task_price = col3.number_input("Avg Task Value (USD)", 5.0, 100.0, 20.0, 1.0)
    commission = col4.slider("TaskOS Commission (%)", 5, 40, 15, 1)

    monthly_gross = properties * tasks_per_property * avg_task_price
    taskos_revenue = monthly_gross * (commission / 100)
    annual_revenue = taskos_revenue * 12

    st.metric("Monthly Gross Volume", f"${monthly_gross:,.0f}")
    st.metric("TaskOS Monthly Revenue", f"${taskos_revenue:,.0f}")
    st.metric("Projected Annual Revenue", f"${annual_revenue:,.0f}")

    growth_df = pd.DataFrame({
        "Month": pd.date_range("2025-01-01", periods=12, freq="M"),
        "Projected Revenue": np.linspace(taskos_revenue, taskos_revenue * 1.5, 12)
    })
    fig_growth = px.line(growth_df, x="Month", y="Projected Revenue", title="Projected Annual Growth", markers=True)
    st.plotly_chart(fig_growth, use_container_width=True)

# ----------------------- PAGE 5: GROWTH -----------------------
elif page == "Growth & Expansion":
    st.header("Expansion Roadmap")
    roadmap = {
        "Phase 1 (2025)": "Pilot Deployment — 100 Properties",
        "Phase 2 (2026)": "Scale to 5,000+ Properties Across U.S.",
        "Phase 3 (2027–2028)": "EU Integration and Full AI Automation"
    }

    for phase, desc in roadmap.items():
        st.markdown(f"**{phase}**: {desc}")

    st.subheader("Global Opportunity Map")
    map_data = pd.DataFrame({
        "City": ["New York", "Paris", "London", "Tokyo", "Dubai"],
        "Lat": [40.7128, 48.8566, 51.5074, 35.6895, 25.2048],
        "Lon": [-74.0060, 2.3522, -0.1278, 139.6917, 55.2708],
        "Assets": [1200, 800, 900, 700, 600]
    })
    fig_map = px.scatter_geo(map_data, lat="Lat", lon="Lon", hover_name="City", size="Assets",
                             projection="natural earth", title="TaskOS Global Expansion Map")
    st.plotly_chart(fig_map, use_container_width=True)

# ----------------------- PAGE 6: FINANCIAL PROJECTIONS -----------------------
elif page == "Financial Projections":
    st.header("Financial Model Overview")
    st.markdown("Projected P&L model for demonstration purposes.")

    df_proj = pd.DataFrame({
        "Year": [2025, 2026, 2027, 2028],
        "Revenue (USD)": [2_000_000, 8_000_000, 18_000_000, 35_000_000],
        "Operating Cost (USD)": [800_000, 3_200_000, 6_000_000, 10_000_000],
        "Net Profit (USD)": [1_200_000, 4_800_000, 12_000_000, 25_000_000]
    })
    st.table(df_proj)

    fig_fin = px.bar(df_proj, x="Year", y=["Revenue (USD)", "Operating Cost (USD)", "Net Profit (USD)"],
                     title="Financial Projection Summary", barmode="group")
    st.plotly_chart(fig_fin, use_container_width=True)
