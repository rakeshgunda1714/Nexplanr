import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="Nexplanr", layout="wide")

st.title("🏗️ Nexplanr – AI Smart Construction Planner")

st.markdown("### Enter Project Details")

col1, col2, col3 = st.columns(3)

with col1:
    plot_area = st.number_input("Plot Area (sq.ft)", 600, 10000, 1200)

with col2:
    rooms = st.number_input("No. of Bedrooms", 1, 6, 2)

with col3:
    floors = st.number_input("No. of Floors", 1, 4, 1)

if st.button("Generate AI Plan"):

    total_area = plot_area * floors
    cost = total_area * 1800
    cement = total_area * 0.4
    steel = total_area * 3.5

    st.success("AI Plan Generated Successfully 🚀")

    st.subheader("📊 Project Summary")
    st.write(f"Total Built-up Area: {total_area} sq.ft")
    st.write(f"Estimated Cost: ₹ {cost:,.0f}")
    st.write(f"Cement Required: {cement:,.0f} bags")
    st.write(f"Steel Required: {steel:,.0f} kg")

    # 2D Floor Plan
    st.subheader("🗺️ 2D Floor Plan")

    fig, ax = plt.subplots()
    width = np.sqrt(plot_area/rooms)

    x = 0
    for i in range(rooms):
        ax.add_patch(plt.Rectangle((x, 0), width, width))
        ax.text(x + 2, width/2, f"Bedroom {i+1}", fontsize=8)
        x += width

    ax.set_xlim(0, x)
    ax.set_ylim(0, width)
    ax.set_title("Auto Generated Layout")
    st.pyplot(fig)

    # 3D Model
    st.subheader("🏢 3D Building View")

    fig3d = go.Figure(data=[go.Mesh3d(
        x=[0,0,10,10,0,0,10,10],
        y=[0,8,8,0,0,8,8,0],
        z=[0,0,0,0,3*floors,3*floors,3*floors,3*floors],
        opacity=0.5
    )])

    st.plotly_chart(fig3d)

    # BOQ Table
    st.subheader("📋 Bill of Quantities")

    boq = pd.DataFrame({
        "Material": ["Cement (bags)", "Steel (kg)"],
        "Quantity": [cement, steel]
    })

    st.dataframe(boq)

st.markdown("---")
st.write("© 2026 Nexplanr | Developed by Rakesh 🚀")
