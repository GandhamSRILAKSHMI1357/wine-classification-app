import streamlit as st
import numpy as np
import pickle
import base64


# Page Config

st.set_page_config(
    page_title="Wine Quality Predictor",
    page_icon="🍷",
    layout="centered"
)


# BACKGROUND IMAGE — ABSOLUTELY UNTOUCHED

def set_bg_image(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_bg_image("wine img.jpg")


# PREMIUM UI (Glass + Cards + Spacing)

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
}

.glass {
    background: rgba(0,0,0,0.55);
    padding: 35px;
    border-radius: 22px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #ffffff;
}

.subtitle {
    text-align: center;
    color: #dddddd;
    margin-bottom: 25px;
}

.section {
    font-size: 22px;
    font-weight: 700;
    margin-bottom: 15px;
    color: #ffffff;
}

.stNumberInput input {
    background-color: rgba(255,255,255,0.12);
    color: white;
    border-radius: 10px;
}

.stButton>button {
    background: linear-gradient(135deg, #ff512f, #dd2476);
    color: white;
    font-size: 20px;
    font-weight: bold;
    padding: 14px;
    border-radius: 16px;
    width: 100%;
    border: none;
}

.result-box {
    margin-top: 25px;
    padding: 25px;
    border-radius: 18px;
    font-size: 22px;
    text-align: center;
    font-weight: bold;
}
.low { background: rgba(255,0,0,0.25); }
.medium { background: rgba(255,165,0,0.25); }
.high { background: rgba(0,255,0,0.25); }
</style>
""", unsafe_allow_html=True)


# Load Model

model = pickle.load(open("finalized_model.sav", "rb"))
scaler = pickle.load(open("scaler_model.sav", "rb"))


# MAIN CARD

st.markdown('<div class="glass">', unsafe_allow_html=True)

st.markdown('<div class="title">🍷 Wine Quality Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">AI-based wine quality analysis using chemical composition</div>', unsafe_allow_html=True)

st.markdown('<div class="section"> Wine Chemical Properties</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    fixed_acidity = st.number_input("Fixed Acidity", value=7.4)
    volatile_acidity = st.number_input("Volatile Acidity", value=0.7)
    citric_acid = st.number_input("Citric Acid", value=0.0)
    residual_sugar = st.number_input("Residual Sugar", value=1.9)
    chlorides = st.number_input("Chlorides", value=0.076)

with col2:
    free_sulfur_dioxide = st.number_input("Free Sulfur Dioxide", value=11.0)
    total_sulfur_dioxide = st.number_input("Total Sulfur Dioxide", value=34.0)
    density = st.number_input("Density", value=0.9978)
    pH = st.number_input("pH Level", value=3.51)
    sulphates = st.number_input("Sulphates", value=0.56)
    alcohol = st.number_input("Alcohol (%)", value=9.4)

st.markdown("<br>", unsafe_allow_html=True)


# PREDICTION

if st.button(" Predict Wine Quality"):

    input_data = np.array([
        fixed_acidity, volatile_acidity, citric_acid,
        residual_sugar, chlorides, free_sulfur_dioxide,
        total_sulfur_dioxide, density, pH, sulphates, alcohol
    ]).reshape(1, -1)

    scaled_data = scaler.transform(input_data)
    prediction = int(round(model.predict(scaled_data)[0]))

    if prediction <= 4:
        st.markdown(
            f'<div class="result-box low">🍷 Quality Score: {prediction}<br>LOW QUALITY WINE</div>',
            unsafe_allow_html=True
        )
    elif prediction <= 6:
        st.markdown(
            f'<div class="result-box medium">🍷 Quality Score: {prediction}<br>MEDIUM QUALITY WINE</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="result-box high">🍷 Quality Score: {prediction}<br>HIGH QUALITY WINE ⭐</div>',
            unsafe_allow_html=True
        )

st.markdown('</div>', unsafe_allow_html=True)








