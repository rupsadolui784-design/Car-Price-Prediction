import streamlit as st
import numpy as np
import pandas as pd
import sys
import pickle
import time
import requests
from streamlit_lottie import st_lottie

# ================================
# CONFIG
# ================================
st.set_page_config(page_title="Car Price AI", layout="wide")

# ================================
# LOAD ANIMATION
# ================================
def load_lottie(url):
    return requests.get(url).json()

car_anim = load_lottie("https://assets9.lottiefiles.com/packages/lf20_3rwasyjy.json")

# ================================
# MULTI IMAGE FUNCTION (UPDATED)
# ================================
def get_car_images(brand):
    images = {
        "Maruti": [
            "https://images6.alphacoders.com/129/thumb-1920-1297809.jpg",
            "https://media.zigcdn.com/media/model/2022/Feb/front-1908956186_930x620.jpg",
            "https://imgd-ct.aeplcdn.com/1056x660/n/cw/ec/113183/maruti-suzuki-baleno-right-rear-three-quarter3.jpeg?isig=0&wm=0&q=75"
        ],
        "Hyundai": [
            "https://images.carexpert.com.au/resize/3000/-/app/uploads/2023/02/2023-Hyundai-Tucson-Elite-N-Line-2.0D-AWD-HERO-16x9-1.jpg",
            "http://listcarbrands.com/wp-content/uploads/2016/03/Hyundai-Emblem.jpg",
            "https://images.carexpert.com.au/resize/3000/-/app/uploads/2022/11/Hyundai-Tucson-Highlander-2.0D-AWD_Hyundai-Tucson-Highlander-9.jpg"
        ],
        "Toyota": [
            "https://static0.carbuzzimages.com/wordpress/wp-content/uploads/2024/11/2025-toyota-camry.jpg",
            "https://scene7.toyota.eu/is/image/toyotaeurope/Toyota-2_logo_toyota?wid=1280&fit=fit,1&ts=1658496691810&resMode=sharp2&op_usm=1.75,0.3,2,0",
            "https://static0.topspeedimages.com/wordpress/wp-content/uploads/2025/07/image-33514.jpeg?q=49&fit=crop&w=825&dpr=2"
        ],
        "Honda": [
            "https://www.honda.ca/-/media/Brands/Honda/Models/CR-V/2026/03-Overview/10-Specifications/MY26_CRV_848x477_Desktop_OverviewSpecsLandscapeBoxCard.png?h=954&iar=0&w=1696&rev=-1&hash=68E2A9AB6929770CB75CF0D232D60127",
            "https://www.honda.ca/-/media/Brands/Honda/Models/CR-V/2026/03-Overview/07-Gallery/Exterior/MY26CRV1248x500DesktopOverviewGalleryExterior082x.png?h=1000&iar=0&w=2496&rev=a88c7c6c822d4f5a8efd7cf7039ff5c2&hash=F9C70AD7745BFEEC80BB1656A439EAA7",
            "https://images.carexpert.com.au/resize/3000/-/app/uploads/2024/01/2024-Honda-Civic-eHEV-LX-review-26.jpg"
        ],
        "BMW": [
            "https://static0.carbuzzimages.com/wordpress/wp-content/uploads/2024/08/bmw_m5_touring-027.jpg",
            "https://cdn.pixabay.com/photo/2016/05/02/23/43/acronym-bmw-1368279_1280.jpg",
            "https://wallpapers.com/images/hd/backside-of-black-bmw-2017-fzgvz0rfldkvz4ht.jpg"
        ],
        "Audi": [
            "https://www.motortrend.com/uploads/2022/07/2023-Audi-E-tron-sportback-6693-front-three-quarter.jpg?w=640&width=640&q=75&format=webp",
            "https://cdn.images.stock.i-motor.net.au/vehicles/large/3021046_230166_11_fdbb5cade027d0a9.jpg",
            "https://st.arenaev.com/specs/audi/audi-q8-sportback-e-tron-2022-rear1.jpg"
        ],
        "Mercedes": [
            "https://cdn.motor1.com/images/mgl/JOXpRA/s1/2023-mercedes-glc-coupe.jpg",
            "https://blog.boon.so/wp-content/uploads/2024/03/mercedez-benz-logo-2-scaled.jpg",
            "https://www.autocar.co.uk/sites/autocar.co.uk/files/images/car-reviews/first-drives/legacy/mercedes-benz-glc-coupe-driving-rear.jpg"
        ],
        "Jaguar": [
            "https://www.topgear.com/sites/default/files/2023/10/007_Jag_F-TYPE_24MY_ZPEdition_Exterior_Front_3Qr_CrystalGrey_PR_111023.jpg",
            "https://wallpapers.com/images/hd/stylish-modern-white-jaguar-car-buf4kwkhwsm3384v.jpg",
            "https://rare-gallery.com/uploads/posts/772746-2015-Startech-F-Type-Coupe-Jaguar-White-Back-view.jpg"
        ],
        "Other": [
            "https://farm5.staticflickr.com/4668/28104825299_793729258a_o.jpg"
        ]
    }
    return images.get(brand, images["Other"])


def smooth_correction(price, present_price):
    
    if present_price <= 3:
        factor = 1.0
    elif present_price >= 10:
        factor = 1.0
    else:
        factor = 1 - ((present_price - 3) / (10 - 3)) * 0.08

    return price * factor

# ================================
# CLEAN CSS
# ================================
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://wallpapercave.com/wp/wp1817392.jpg");
    background-size: cover;
    background-position: center;
}
[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.65);
}
.main { position: relative; z-index: 1; }
.center { text-align: center; color: white; }

section.main > div.block-container > div > div {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(10px);
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
}

.price {
    font-size: 48px;
    font-weight: bold;
    color: #00ffcc;
    text-align: center;
}

.stButton>button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    border-radius: 12px;
    height: 3em;
    font-size: 18px;
}

label, .stSelectbox, .stNumberInput, .stSlider {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# ================================
# LOAD MODELS
# ================================
model = pickle.load(open("model3.pkl", "rb"))
columns = pickle.load(open("columns3.pkl", "rb"))

# ================================
# HEADER
# ================================
st.markdown("<h1 class='center'>🚗 Smart Car Price Estimator</h1>", unsafe_allow_html=True)
st.markdown("<p class='center'>AI-powered resale valuation system</p>", unsafe_allow_html=True)

st_lottie(car_anim, height=150)

# ================================
# INPUTS
# ================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📋 Car Details")
    present_price = st.number_input("Present Price (₹ in lakhs)", 0.0, 100.0, 5.0, 0.1)
    kms_driven = st.number_input("Kilometers Driven", 0, 500000, 20000, 1000)
    owner = st.selectbox("Owners", [0, 1, 2, 3])
    year = st.slider("Year", 2000, 2025, 2018)

with col2:
    st.subheader("⚙️ Specifications")
    fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel"])
    seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
    transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
    brand = st.selectbox("Brand", [
        "Maruti", "Hyundai", "Honda", "Toyota",
        "BMW", "Audi", "Mercedes", "Jaguar", "Other"
    ])

# ================================
# SHOW MULTIPLE CAR IMAGES
# ================================
# ================================
# SHOW CAR IMAGES (FIXED LAYOUT)
# ================================
image_urls = get_car_images(brand)

# BIG IMAGE (Hero)
st.markdown(f"""
<div style="margin-bottom:15px;">
    <img src="{image_urls[0]}" style="
        width:100%;
        height:350px;
        object-fit:cover;
        border-radius:15px;
    ">
</div>
""", unsafe_allow_html=True)


# SMALL IMAGES (Same size)
if len(image_urls) > 1:
    img2 = image_urls[1] if len(image_urls) > 1 else image_urls[0]
    img3 = image_urls[2] if len(image_urls) > 2 else image_urls[0]

    st.markdown(f"""
    <div style="display:flex; gap:15px;">
        <img src="{img2}" style="
            width:50%;
            height:200px;
            object-fit:cover;
            border-radius:15px;
        ">
        <img src="{img3}" style="
            width:50%;
            height:200px;
            object-fit:cover;
            border-radius:15px;
        ">
    </div>
    """, unsafe_allow_html=True)


# ================================
# FEATURE ENGINEERING
# ================================
age = 2025 - year
price_per_year = present_price / (age + 1)
km_per_year = kms_driven / (age + 1)
kms_log = np.log1p(kms_driven)
age_km = age * kms_log
premium = 1 if brand in ["BMW", "Audi", "Mercedes", "Jaguar"] else 0

input_dict = {
    'Present_Price': present_price,
    'Driven_kms': kms_log,
    'Owner': owner,
    'Age': age,
    'Price_per_year': price_per_year,
    'KM_per_year': km_per_year,
    'Is_Premium': premium,
    'Age_x_KM': age_km
}

input_df = pd.DataFrame([input_dict])

for col in columns:
    if col not in input_df.columns:
        input_df[col] = 0

if fuel_type == "Petrol":
    input_df['Fuel_Type_Petrol'] = 1
elif fuel_type == "Diesel":
    input_df['Fuel_Type_Diesel'] = 1

if seller_type == "Individual":
    input_df['Seller_Type_Individual'] = 1

if transmission == "Manual":
    input_df['Transmission_Manual'] = 1

brand_col = f"Brand_{brand}"
if brand_col in input_df.columns:
    input_df[brand_col] = 1

input_df = input_df[columns]

# ================================
# FORMATTER
# ================================
def format_price(price_lakh):
    return f"₹ {price_lakh * 100000:,.0f}"

# ================================
# PREDICT
# ================================
st.markdown("---")

if st.button("🚀 Predict Price"):

    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    ratio = model.predict(input_df)[0]
    present_price_val = input_df['Present_Price'].values[0]
    
    prediction = ratio * present_price_val
    
    # Apply smooth correction
    prediction = smooth_correction(prediction, present_price_val)

    low = prediction * 0.9
    high = prediction * 1.1

    st.markdown(f"<div class='price'>{format_price(prediction)}</div>", unsafe_allow_html=True)
    st.caption(f"Range: {format_price(low)} - {format_price(high)}")

    # ================================
    # ANALYTICS
    # ================================
    st.markdown("## 📊 Price Explanation")

    colA, colB, colC = st.columns(3)

    colA.metric(
        "Car Age",
        f"{age} Years",
        delta="Higher depreciation" if age > 7 else "Moderate impact"
    )

    usage = "High" if kms_driven > 50000 else "Moderate" if kms_driven > 20000 else "Low"
    colB.metric("Usage", usage, delta=f"{kms_driven:,} km")

    colC.metric(
        "Brand",
        "Premium" if premium else "Standard",
        delta="Better resale" if premium else ""
    )

    st.markdown("---")

    price_df = pd.DataFrame({
        "Scenario": ["Low", "Expected", "High"],
        "Price": [low, prediction, high]
    })

    st.bar_chart(price_df.set_index("Scenario"))

    st.markdown("### 🧠 Final Insight")

    st.write(f"""
- Car age (**{age} years**) reduces value  
- Usage (**{kms_driven:,} km**) affects resale  
- Estimated price: **{format_price(prediction)}**  
- Range: **{format_price(low)} – {format_price(high)}**
""")