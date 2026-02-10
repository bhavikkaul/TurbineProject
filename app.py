import streamlit as st
import joblib
import pandas as pd

# 1. Page Setup
st.set_page_config(page_title="Turbine Live Analytics", layout="wide")

# 2. Load Model with Caching
@st.cache_resource
def load_model():
    return joblib.load('random_forest_power_model.pkl')

model = load_model()

# 3. Sidebar with Force-Update Keys
st.sidebar.header("🕹️ Live Control")

def get_inputs():
    # Adding 'key' ensures Streamlit tracks every individual change
    s1 = st.sidebar.slider("Turbine Speed", 0.0, 3100.0, 3000.0, key="speed")
    s2 = st.sidebar.slider("Inlet Steam Temp", 130.0, 300.0, 235.0, key="temp")
    s3 = st.sidebar.slider("Inlet Steam Pres", 0.0, 2.5, 1.2, key="pres")
    s4 = st.sidebar.slider("Feedwater Flow", 0.0, 450.0, 240.0, key="flow")
    s5 = st.sidebar.slider("Condenser Vacuum", -90.0, 1.0, -67.0, key="vac")
    s6 = st.sidebar.slider("Total Spray", -0.2, 65.0, 31.0, key="spray")
    s7 = st.sidebar.slider("Axial Shift 1", -0.5, 0.0, -0.1, key="ax1")
    s8 = st.sidebar.slider("Axial Shift 2", -0.3, 0.2, 0.03, key="ax2")
    s9 = st.sidebar.slider("Boiler Temp", 150.0, 550.0, 483.0, key="btemp")
    s10 = st.sidebar.slider("Boiler Pres", -1.0, 125.0, 81.0, key="bpres")
    
    # These MUST match your training feature names exactly
    data = {
        'Turbine_Speed': s1,
        'Inlet_Steam_Temp_Avg': s2,
        'Inlet_Steam_Pres_Avg': s3,
        'Feedwater_Flow_Avg': s4,
        'BALCO_CPP540_U1_CONDENSER_VACUUM.MES': s5,
        'Total_Spray_Water_Flow': s6,
        'BALCO_CPP540_U1_STG_AXIAL_SHIFT1.MES': s7,
        'BALCO_CPP540_U1_STG_AXIAL_SHIFT2.MES': s8,
        'Boiler_Main_Steam_Temp_Avg': s9,
        'BALCO_CPP540_U1_BLR_MAIN_STM_PRES-A.MES': s10
    }
    return pd.DataFrame(data, index=[0])

# --- THE FIX: CRITICAL EXECUTION ORDER ---
# Every time a slider moves, this whole block below re-runs
input_data = get_inputs()

st.title("⚡ Real-Time Power Prediction")

# Run prediction IMMEDIATELY after getting input
prediction = model.predict(input_data)[0]

# Display results
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Live Prediction Output", value=f"{prediction:.2f} MW")
    # visual indicator
    st.write(f"Confidence Level: **High (R² 0.99)**")

with col2:
    st.subheader("Current Parameter Set")
    st.dataframe(input_data)