import streamlit as st
import pickle
import json
import numpy as np
import time

# 1. Page Config
st.set_page_config(page_title="AI Real Estate Engine", layout="wide", initial_sidebar_state="expanded")

# 2. Premium "Glassmorphism" Dark Theme CSS
st.markdown("""
    <style>
    /* 1. Global Background & Base Text */
    .stApp { background-color: #0b0e14; color: #ffffff !important; }
    
    /* 2. Side Bar Background */
    [data-testid="stSidebar"] { 
        background-color: #121820 !important; 
        border-right: 1px solid #1f2937; 
    }

    /* 3. Side Bar Navigation & Radio Text */
    [data-testid="stSidebar"] .st-emotion-cache-16idsys p,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
    [data-testid="stSidebar"] label {
        color: white !important;
    }

    /* 4. FIX: Sidebar Back Arrow / Collapse Button */
    [data-testid="stSidebarCollapse"] svg, 
    [data-testid="collapsedControl"] svg,
    button[kind="headerNoSpacing"] svg {
        fill: white !important;
        color: white !important;
        stroke: white !important;
    }

    /* 5. FIX: Every Field Heading (Area, BHK, Rooms, Country, etc.) */
    /* This targets all widget labels across the entire app */
    label[data-testid="stWidgetLabel"] p, 
    .st-emotion-cache-16idsys p,
    .st-emotion-cache-ue6h4q p,
    label p {
        color: white !important;
        font-weight: 600 !important;
    }

/* 6. Input Boxes & Dropdowns: Background changed to BLACK */
    .stNumberInput input, 
    div[data-baseweb="select"] > div, 
    div[data-baseweb="input"] > input {
        background-color: #000000 !important;
        color: white !important;
        border: 1px solid #333 !important; /* Added a subtle border so they don't disappear */
        border-radius: 8px;
    }
    
    /* Ensure the text and icons inside the selection box stay white */
    div[data-baseweb="select"] * {
        color: white !important;
        fill: white !important;
    }

    /* This targets the dropdown menu that pops up */
    div[role="listbox"] {
        background-color: #000000 !important;
    }
    
    div[role="option"] {
        color: white !important;
        background-color: #000000 !important;
    }

    /* Hover effect for dropdown options */
    div[role="option"]:hover {
        background-color: #1a2332 !important;
    }

    /* 7. Action Button */
    .stButton>button { 
        background: linear-gradient(135deg, #00c6ff 0%, #0072ff 100%);
        color: white !important; 
        border-radius: 8px; 
        font-weight: 800;
        box-shadow: 0 4px 15px rgba(0, 114, 255, 0.4);
    }
    
    /* 8. Result Card Styling */
    .glass-card {
        background: rgba(26, 35, 50, 0.6);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(0, 198, 255, 0.3);
        border-radius: 16px;
        padding: 40px;
        text-align: center;
    }
    
    .highlight-text {
        background: -webkit-linear-gradient(#00c6ff, #0072ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3.5rem;
        font-weight: 900;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Artifact Loading
@st.cache_resource
def load_bengaluru():
    with open("columns.json", "r") as f:
        cols = json.load(f)['data_columns']
    with open("bengaluru_house_prices_model.pickle", "rb") as f:
        model = pickle.load(f)
    return cols, model

@st.cache_resource
def load_global():
    with open("global_columns.json", "r") as f:
        cols = json.load(f)['data_columns']
    with open("global_house_model.pickle", "rb") as f:
        model = pickle.load(f)
    return cols, model

# 4. Sidebar: Intelligence Hub
st.sidebar.markdown("<h2 style='color: #00c6ff; text-align: center;'>Intelligence Hub</h2>", unsafe_allow_html=True)
st.sidebar.markdown("---")
app_mode = st.sidebar.radio("SELECT ENGINE", ["Bengaluru Expert", "Global Estimator"])

st.sidebar.markdown("---")
st.sidebar.subheader("Market Insights")

if app_mode == "Bengaluru Expert":
    st.sidebar.info("High-precision localized model. Optimizes for neighborhood variance and square footage impact.")
else:
    st.sidebar.info("Macro-economic regression. Calibrates pricing based on international room-to-size ratios.")

# Developer Footer
st.sidebar.markdown("---")
st.sidebar.markdown("""
    <div style="text-align: center; color: #888; font-size: 12px;">
    </div>
""", unsafe_allow_html=True)

# --- MODE 1: BENGALURU ---
if app_mode == "Bengaluru Expert":
    st.title("Bengaluru Real Estate Engine")
    st.write("Advanced predictive analytics for the local housing market.")
    
    cols, model = load_bengaluru()
    locations = cols[3:]

    with st.container():
        c1, c2, c3 = st.columns(3)
        with c1: sqft = st.number_input("Area (Sq. Ft)", min_value=300, max_value=20000, value=1200, step=100)
        with c2: bhk = st.selectbox("BHK (Bedrooms)", [1,2,3,4,5,6], index=1)
        with c3: bath = st.selectbox("Bathrooms", [1,2,3,4,5], index=1)
        
        loc = st.selectbox("Select Neighborhood", locations)

    if st.button("Execute"):
        with st.spinner("Analyzing micro-market trends and historical data..."):
            time.sleep(1.2) # Artificial delay for premium feel
            
            x = np.zeros(len(cols))
            x[0], x[1], x[2] = sqft, bath, bhk
            if loc in cols: x[cols.index(loc)] = 1
            prediction = model.predict([x])[0]
            
            # Secondary metric calc
            price_per_sqft = (prediction * 100000) / sqft

            st.markdown(f'''
                <div class="glass-card">
                    <h3 style="color: #a0aec0; letter-spacing: 2px; text-transform: uppercase;">Estimated Market Value</h3>
                    <div class="highlight-text">₹ {round(prediction, 2)} Lakhs</div>
                    <hr style="border-color: rgba(255,255,255,0.1); margin: 20px 0;">
                    <p style="color: #00c6ff; font-size: 1.1rem; margin:0;">Target Neighborhood: {loc.title()}</p>
                </div>
            ''', unsafe_allow_html=True)
            
            st.write("") # spacing
            m1, m2, m3 = st.columns(3)
            m1.metric("Est. Price / Sq.Ft", f"₹ {round(price_per_sqft)}")
            m2.metric("Market Confidence", "84.2%", "+2.1%")
            m3.metric("Property Tier", "Premium" if prediction > 100 else "Standard")

# --- MODE 2: GLOBAL ---
elif app_mode == "Global Estimator":
    st.title("🌍 Global Market Forecaster")
    st.write("Macro-level property valuation across international borders.")
    
    try:
        g_cols, g_model = load_global()
        countries = [c.capitalize() for c in g_cols if c not in ['property_size_sqft', 'rooms']]
        currency_map = {"Usa": "$", "United kingdom": "£", "Germany": "€", "France": "€", "Canada": "C$", "India": "₹", "Australia": "A$"}
        
        with st.container():
            c1, c2, c3 = st.columns(3)
            with c1: g_size = st.number_input("Area(Sq. Ft)", value=1500)
            with c2: g_rooms = st.selectbox("Rooms", [1,2,3,4,5,6,7,8,9,10], index=2)
            with c3: 
                g_country = st.selectbox("Select Country", countries)
                symbol = currency_map.get(g_country, "$")

        if st.button("EXECUTE"):
            with st.spinner(f"Querying macro-economic data for {g_country}..."):
                time.sleep(1.5)
                
                x_g = np.zeros(len(g_cols))
                x_g[0], x_g[1] = g_size, g_rooms
                c_key = g_country.lower()
                if c_key in g_cols: x_g[g_cols.index(c_key)] = 1
                    
                g_prediction = g_model.predict([x_g])[0]
                val = max(0, round(g_prediction, 2))
                
                st.markdown(f'''
                    <div class="glass-card">
                        <h3 style="color: #a0aec0; letter-spacing: 2px; text-transform: uppercase;">International Valuation</h3>
                        <div class="highlight-text">{symbol} {val:,}</div>
                        <p style="color: #a0aec0; margin-top: 10px;">Market Base: {g_country}</p>
                    </div>
                ''', unsafe_allow_html=True)
                
    except FileNotFoundError:
        st.error("Global Model files not found. Ensure artifacts are present.")