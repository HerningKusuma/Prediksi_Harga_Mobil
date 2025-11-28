
import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title='Prediksi Harga Mobil', layout='wide')

# Load Model
with open("model_car_price.pkl", "rb") as f:
    model = pickle.load(f)

# CSS Premium
st.markdown('''
<style>
    .main-title {
        font-size: 40px;
        font-weight: bold;
        color: #003366;
        text-align: center;
        margin-bottom: 5px;
    }
    .sub-title {
        font-size: 20px;
        color: #444444;
        text-align: center;
        margin-bottom: 40px;
    }
    .prediction-box {
        padding: 25px;
        background-color: #e8f1ff;
        border-radius: 12px;
        text-align: center;
        font-size: 26px;
        font-weight: bold;
        color: #003366;
        border: 2px solid #bcd4ff;
    }
</style>
''', unsafe_allow_html=True)

st.markdown('<h1 class="main-title">Prediksi Harga Mobil</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Masukkan detail mobil untuk memprediksi harga dalam Rupiah</p>', unsafe_allow_html=True)

with st.form("input_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        CarModel = st.text_input("Model Mobil")
        CarBrand = st.text_input("Brand Mobil")
        fueltype = st.selectbox("Tipe Bahan Bakar", ["Gas", "Diesel"])
        aspiration = st.selectbox("Aspiration", ["Std", "Turbo"])
        doornumber = st.selectbox("Jumlah Pintu", ["Two", "Four"])

    with col2:
        carbody = st.selectbox("Tipe Body", ["Sedan", "Hatchback", "Wagon", "Hardtop", "Convertible"])
        drivewheel = st.selectbox("Jenis Penggerak", ["Fwd", "Rwd", "4wd"])
        enginelocation = st.selectbox("Lokasi Mesin", ["Front", "Rear"])
        enginetype = st.selectbox("Tipe Mesin", ["Dohc", "Ohc", "Ohv", "L", "Rotary"])
        cylindernumber = st.selectbox("Jumlah Silinder", ["Two", "Three", "Four", "Five", "Six", "Eight"])

    with col3:
        fuelsystem = st.selectbox("Fuel System", ["Mfi", "Spdi", "2bbl", "1bbl", "4bbl", "Idi"])
        wheelbase = st.number_input("Wheelbase", 80.0, 140.0, 100.0)
        carlength = st.number_input("Car Length", 130.0, 220.0, 160.0)
        carwidth = st.number_input("Car Width", 60.0, 90.0, 66.0)
        carheight = st.number_input("Car Height", 45.0, 70.0, 55.0)
        curbweight = st.number_input("Curb Weight", 1000, 5000, 2500)
        enginesize = st.number_input("Engine Size (cc)", 50, 500, 150)
        boreratio = st.number_input("Bore Ratio", 2.0, 5.0, 3.0)
        stroke = st.number_input("Stroke", 2.0, 5.0, 3.0)
        compressionratio = st.number_input("Compression Ratio", 7.0, 25.0, 10.0)
        horsepower = st.number_input("Horsepower", 40, 300, 100)
        peakrpm = st.number_input("Peak RPM", 4000, 7000, 5000)
        citympg = st.number_input("City MPG", 10, 60, 25)
        highwaympg = st.number_input("Highway MPG", 10, 70, 30)

    submit = st.form_submit_button("Prediksi Harga Mobil")

if submit:

    CarModel = CarModel.title()
    CarBrand = CarBrand.title()

    input_df = pd.DataFrame([{
        "CarModel": CarModel,
        "CarBrand": CarBrand,
        "fueltype": fueltype,
        "aspiration": aspiration,
        "doornumber": doornumber,
        "carbody": carbody,
        "drivewheel": drivewheel,
        "enginelocation": enginelocation,
        "enginetype": enginetype,
        "cylindernumber": cylindernumber,
        "fuelsystem": fuelsystem,
        "wheelbase": wheelbase,
        "carlength": carlength,
        "carwidth": carwidth,
        "carheight": carheight,
        "curbweight": curbweight,
        "enginesize": enginesize,
        "boreratio": boreratio,
        "stroke": stroke,
        "compressionratio": compressionratio,
        "horsepower": horsepower,
        "peakrpm": peakrpm,
        "citympg": citympg,
        "highwaympg": highwaympg
    }])

    pred_usd = model.predict(input_df)[0]
    pred_idr = pred_usd * 16000

    st.markdown(
        f'''
        <div class="prediction-box">
            Prediksi Harga Mobil:<br>
            Rp {pred_idr:,.0f}
        </div>
        ''',
        unsafe_allow_html=True
    )
