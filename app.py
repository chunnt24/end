import streamlit as st
import pandas as pd
import joblib

# Cấu hình trang
st.set_page_config(
    page_title="Dự đoán giá xe ô tô",
    page_icon="🚗",
    layout="wide"
)

# Load model
model = joblib.load("models/best_model.pkl")

# Load dữ liệu
df = pd.read_csv("data/processed/clean_car_data.csv")

st.markdown(
    """
    <h1 style='text-align: center; color: #1E90FF;'>
    🚗 DỰ ĐOÁN GIÁ XE Ô TÔ
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='text-align: center; font-size:18px;'>
    Nhập thông tin xe để dự đoán giá bán
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# Chia giao diện thành 2 cột
col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox(
        "Chọn hãng xe",
        sorted(df["brand"].unique())
    )

    filtered_models = df[
        df["brand"] == brand
    ]["model"].unique()

    model_name = st.selectbox(
        "Chọn dòng xe",
        sorted(filtered_models)
    )

    year = st.number_input(
        "Năm sản xuất",
        min_value=1990,
        max_value=2025,
        value=2020
    )


with col2:
    mileage = st.number_input(
        "Số km đã đi",
        min_value=0,
        value=50000
    )

    area = st.selectbox(
        "Khu vực",
        sorted(df["area"].unique())
    )

    fuel = st.selectbox(
        "Loại nhiên liệu",
        sorted(df["fuel"].unique())
    )

    gearbox = st.selectbox(
        "Hộp số",
        sorted(df["gearbox"].unique())
    )


st.divider()


# Nút dự đoán
if st.button("🔍 Dự đoán giá xe"):

    input_data = pd.DataFrame({
        "brand": [brand],
        "model": [model_name],
        "year": [year],
        "mileage": [mileage],
        "area": [area],
        "fuel": [fuel],
        "gearbox": [gearbox]
    })

    X = pd.get_dummies(
        input_data,
        columns=[
            "brand",
            "model",
            "area",
            "fuel",
            "gearbox"
        ]
    )

    train_columns = pd.read_csv(
        "data/X_test.csv"
    ).columns

    X = X.reindex(
        columns=train_columns,
        fill_value=0
    )

    prediction = model.predict(X)[0]

    st.success("Dự đoán thành công!")

    st.metric(
        label="💰 Giá xe dự đoán",
        value=f"{prediction:,.0f} VNĐ"
    )


