import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load required files
rfm = pd.read_csv("rfm_clustered.csv", index_col=0)
product_similarity = pd.read_csv("product_similarity.csv", index_col=0)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("kmeans_model.pkl", "rb") as f:
    kmeans = pickle.load(f)

# ------------------- UI Styling -------------------
st.set_page_config(page_title="Shopper Spectrum", layout="wide")
st.markdown("""
    <style>
    .main {background: linear-gradient(to right, #0f2027, #203a43, #2c5364); color: white;}
    .stButton>button {
        background-color: #1DB954;
        color: white;
        font-size: 20px;
        border-radius: 12px;
        padding: 15px 30px;
    }
    .stTextInput>div>div>input {font-size: 18px;}
    h1, h2, h3 {color: #FFD700; text-shadow: 1px 1px 2px black;}
    footer {position: fixed; bottom: 0; width: 100%; text-align: center; color: #ccc;}
    </style>
    <div class="main">
""", unsafe_allow_html=True)

# ------------------- Sidebar Navigation -------------------
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/263/263115.png", width=80)
st.sidebar.title("🛍️ Shopper Spectrum")
st.sidebar.markdown("### Welcome to Smart Analytics")
page = st.sidebar.radio("Navigate to", ["🏠 Home", "📌 Features", "ℹ️ About"])
st.sidebar.markdown("---")
st.sidebar.markdown("Made by **Mrityunjay**")

st.title("🛍️ Shopper Spectrum")
st.markdown("## Your One-Stop Shop for Smart Segmentation & Recommendations")

# ------------------- Pages -------------------
if page == "🏠 Home":
    st.markdown("""
    ### 👋 Welcome!
    Use the buttons below to explore features like customer segmentation and product recommendations to level up your e-commerce strategy.
    """)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🧠 Go to Customer Segmentation"):
            st.session_state.page = "Customer Segmentation"
    with col2:
        if st.button("📦 Go to Product Recommendations"):
            st.session_state.page = "Product Recommendations"

# Temporary page state fallback if buttons are clicked
page = st.session_state.get("page", page)

if page == "📌 Features":
    st.markdown("""
    ### 🔧 Key Features
    - 📊 RFM-based Customer Segmentation
    - 🤝 Product Recommendations using Collaborative Filtering
    - 📈 EDA & Clustering Visualizations
    - 🖥️ Streamlit App Interface
    """)

elif page == "ℹ️ About":
    st.markdown("""
    ### ℹ️ About
    Shopper Spectrum is a smart analytics tool designed to help e-commerce businesses identify valuable customers and suggest relevant products using machine learning.
    """)

elif page == "Customer Segmentation":
    st.markdown("<h2 style='font-size:30px;'>🧠 Customer Segmentation</h2>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        recency = st.number_input("Recency (days)", min_value=0, max_value=365)
    with col2:
        frequency = st.number_input("Frequency (transactions)", min_value=0)
    with col3:
        monetary = st.number_input("Monetary Value ($)", min_value=0.0)

    if st.button("Predict Cluster"):
        rfm_input = scaler.transform([[recency, frequency, monetary]])
        cluster = kmeans.predict(rfm_input)[0]

        if recency < 60 and frequency > 10 and monetary > 1000:
            segment = 'High-Value'
        elif frequency >= 5:
            segment = 'Regular'
        elif recency > 150:
            segment = 'At-Risk'
        else:
            segment = 'Occasional'

        st.success(f"📊 Predicted Cluster: {cluster} → Segment: **{segment}**")

elif page == "Product Recommendations":
    st.markdown("<h2 style='font-size:30px;'>📦 Product Recommendations</h2>", unsafe_allow_html=True)

    product_input = st.text_input("Enter Product Code (e.g. 85123A):")
    if st.button("Get Recommendations"):
        if product_input not in product_similarity.columns:
            st.error("❌ Product code not found in similarity matrix.")
        else:
            recs = product_similarity[product_input].sort_values(ascending=False)[1:6]
            st.markdown("### 🎯 Recommended Products")
            for i, rec in enumerate(recs.index, 1):
                st.markdown(f"{i}. **Product Code:** {rec}")

# ------------------- Footer -------------------
st.markdown("""
---

</div> <!-- closes main div -->
""", unsafe_allow_html=True)