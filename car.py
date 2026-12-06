
import streamlit as st
import numpy as np
import pandas as pd
import pickle
import time
import requests
from streamlit_lottie import st_lottie

# ================================
# CONFIG
# ================================
st.set_page_config(
    page_title="Car Price AI",
    layout="wide"
)

# ================================
# LOAD ANIMATION
# ================================
def load_lottie(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception:
        return None


car_anim = load_lottie(
    "https://assets9.lottiefiles.com/packages/lf20_3rwasyjy.json"
)

# ================================
# MULTI IMAGE FUNCTION
# ORIGINAL IMAGE LINKS PRESERVED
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


# ================================
# CLEAN CSS
# ================================
st.markdown("""
<style>

[data-testid="stAppViewContainer"] {
    background-image: url("https://wallpapercave.com/wp/wp1817392.jpg");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.65);
}

.main {
    position: relative;
    z-index: 1;
}

.center {
    text-align: center;
    color: white;
}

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
    border: none;
}

label, .stSelectbox, .stNumberInput, .stSlider {
    color: white !important;
}

</style>
""", unsafe_allow_html=True)


# ================================
# LOAD MODELS
# ================================
@st.cache_resource
def load_models():

    with open("model3.pkl", "rb") as f:
        model = pickle.load(f)

    with open("columns3.pkl", "rb") as f:
        columns = pickle.load(f)

    return model, list(columns)


try:
    model, columns = load_models()

except Exception as e:
    st.error(f"Unable to load model files: {e}")
    st.stop()


# ================================
# HEADER
# ================================
st.markdown(
    "<h1 class='center'>🚗 Smart Car Price Estimator</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p class='center'>AI-powered resale valuation system</p>",
    unsafe_allow_html=True
)

if car_anim:
    st_lottie(car_anim, height=150)


# ================================
# INPUTS
# ================================
st.info(
    "ℹ️ Model trained on vehicle data from 2003–2018. "
    "Predictions are intended for vehicles within this manufacturing-year range."
)


# ================================
# BRAND PRICE CALLBACK
# ================================
def update_brand_price():

    selected_brand = st.session_state["brand"]

    if selected_brand in ["BMW", "Audi", "Mercedes", "Jaguar"]:
        st.session_state["present_price"] = 15.0

    elif selected_brand in ["Honda", "Toyota"]:
        st.session_state["present_price"] = 5.0

    else:
        st.session_state["present_price"] = 3.0


col1, col2 = st.columns(2)

with col1:

    st.subheader("📋 Car Details")

    # BRAND SELECTION
    brand = st.selectbox(
        "Brand",
        [
            "Maruti",
            "Hyundai",
            "Honda",
            "Toyota",
            "BMW",
            "Audi",
            "Mercedes",
            "Jaguar",
            "Other"
        ],
        key="brand",
        on_change=update_brand_price
    )

    # DETERMINE MINIMUM PRICE
    if brand in ["BMW", "Audi", "Mercedes", "Jaguar"]:
        min_price = 10.0
        price_category = "Luxury"

    elif brand in ["Honda", "Toyota"]:
        min_price = 3.0
        price_category = "Mid-range"

    else:
        min_price = 0.5
        price_category = "Budget"

    # INITIAL DEFAULT PRICE
    if "present_price" not in st.session_state:
        st.session_state["present_price"] = 3.0

    present_price = st.number_input(
        "Present Price (₹ Lakhs)",
        min_value=min_price,
        max_value=100.0,
        step=0.5,
        key="present_price"
    )

    st.caption(
        f"Minimum price for {price_category} vehicles: ₹{min_price} lakh"
    )

    kms_driven = st.number_input(
        "Kilometers Driven",
        min_value=0,
        max_value=500000,
        value=20000,
        step=1000
    )

    owner = st.selectbox(
        "Owners",
        [0, 1, 2, 3]
    )

    year = st.slider(
        "Manufacturing Year",
        2003,
        2018,
        2015
    )


with col2:

    st.subheader("⚙️ Specifications")

    fuel_type = st.selectbox(
        "Fuel Type",
        ["Petrol", "Diesel"]
    )

    seller_type = st.selectbox(
        "Seller Type",
        ["Dealer", "Individual"]
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic"]
    )


# ================================
# SHOW CAR IMAGES
# ================================
image_urls = get_car_images(brand)

# BIG IMAGE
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


# SMALL IMAGES
if len(image_urls) > 1:

    img2 = image_urls[1]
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
# MATCHES TRAINING NOTEBOOK
# ================================

# Same reference year used during training
age = 2026 - year
age_squared = age ** 2

# Transform kilometres
kms_log = np.log1p(kms_driven)

# Brand segmentation
luxury_brands = ["BMW", "Audi", "Mercedes", "Jaguar"]
mid_brands = ["Honda", "Toyota"]

if brand in luxury_brands:
    brand_type = "Luxury"

elif brand in mid_brands:
    brand_type = "Mid"

else:
    brand_type = "Budget"


# Create numerical features
price_per_year = present_price / (age + 1)

km_per_year = kms_log / (age + 1)

log_present_price = np.log1p(present_price)

km_per_price = kms_log / (present_price + 1)

luxury_age = (
    1 if brand_type == "Luxury" else 0
) * age

age_x_km = age * kms_log

km_price = kms_log * present_price


# Build input dictionary
input_dict = {

    "Present_Price": present_price,

    "Driven_kms": kms_log,

    "Owner": owner,

    "Age": age,

    "Age_squared": age ** 2,

    "Price_per_year": price_per_year,

    "KM_per_year": km_per_year,

    "Log_Present_Price": log_present_price,

    "KM_per_price": km_per_price,

    "Luxury_Age": luxury_age,

    "Age_x_KM": age_x_km,

    "KM_Price": km_price,

    "Fuel_Type_Petrol": 1 if fuel_type == "Petrol" else 0,

    "Fuel_Type_Diesel": 1 if fuel_type == "Diesel" else 0,

    "Selling_type_Dealer": 1 if seller_type == "Dealer" else 0,

    "Selling_type_Individual": 1 if seller_type == "Individual" else 0,

    "Transmission_Manual": 1 if transmission == "Manual" else 0,

    "Transmission_Automatic": 1 if transmission == "Automatic" else 0,

    "Brand_Type_Budget": 1 if brand_type == "Budget" else 0,

    "Brand_Type_Mid": 1 if brand_type == "Mid" else 0,

    "Brand_Type_Luxury": 1 if brand_type == "Luxury" else 0
}


# Convert to DataFrame
input_df = pd.DataFrame([input_dict])


# Ensure exact training columns and order
input_df = input_df.reindex(
    columns=columns,
    fill_value=0
)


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

    if present_price <= 0:

        st.error("Present Price must be greater than zero.")

    else:

        with st.spinner("Analyzing car details..."):

            progress = st.progress(0)

            for i in range(100):
                time.sleep(0.01)
                progress.progress(i + 1)

            # Predict price ratio
            ratio = model.predict(input_df)[0]

            # Convert ratio into selling price
            prediction = ratio * present_price

        if not np.isfinite(prediction) or prediction < 0:

            st.error("The model returned an invalid prediction.")

        else:

            low = prediction * 0.9
            high = prediction * 1.1

            # ================================
            # PREDICTED PRICE
            # ================================
            st.markdown(
                f"<div class='price'>{format_price(prediction)}</div>",
                unsafe_allow_html=True
            )

            st.caption(
                f"Estimated range: {format_price(low)} - {format_price(high)}"
            )

            # ================================
            # ANALYTICS
            # ================================
            st.markdown("## 📊 Price Explanation")

            colA, colB, colC = st.columns(3)

            colA.metric(
                "Car Age",
                f"{age} Years",
                delta=(
                    "Higher depreciation"
                    if age > 7
                    else "Moderate impact"
                )
            )

            usage = (
                "High" if kms_driven > 50000
                else "Moderate" if kms_driven > 20000
                else "Low"
            )

            colB.metric(
                "Usage",
                usage,
                delta=f"{kms_driven:,} km"
            )

            colC.metric(
                "Brand",
                "Premium" if brand_type == "Luxury" else "Standard",
                delta=(
                    "Luxury category"
                    if brand_type == "Luxury"
                    else "Standard category"
                )
            )

            st.markdown("---")

            # ================================
            # PRICE SCENARIOS
            # ================================
            price_df = pd.DataFrame({

                "Scenario": [
                    "Low",
                    "Expected",
                    "High"
                ],

                "Price": [
                    low,
                    prediction,
                    high
                ]

            })

            st.bar_chart(
                price_df.set_index("Scenario")
            )

            # ================================
            # FINAL INSIGHT
            # ================================
            st.markdown("### 🧠 Final Insight")

            st.write(f"""
            - Car age (**{age} years**) influences depreciation.
            - Usage (**{kms_driven:,} km**) affects resale value.
            - Brand category: **{brand_type}**
            - Estimated selling price: **{format_price(prediction)}**
            - Estimated range: **{format_price(low)} – {format_price(high)}**
            """)

            st.caption(
                "This estimate is generated by a machine learning model "
                "and should be treated as an indicative resale valuation."
            )