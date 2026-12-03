# Streamlit screen
import streamlit as st
import requests

url = "http://127.0.0.1:5000"

# remember if user is logged in
if "login" not in st.session_state:
    st.session_state.login = False

# ---------- LOGIN PAGE ----------
if st.session_state.login == False:
    st.title("Login")
    name = st.text_input("Username")
    pwd = st.text_input("Password", type="password")
    if st.button("Login"):
        r = requests.post(url + "/login", json={"username": name, "password": pwd}).json()
        if r["ok"]:
            st.session_state.login = True
            st.rerun()
        else:
            st.error(r["message"])
    st.stop()

# ---------- PREDICTION PAGE ----------
st.title("Predict Heart Disease")

if st.button("Logout"):
    st.session_state.login = False
    st.rerun()

age = st.number_input("Age", value=40)
sex = st.selectbox("Sex", ["Male", "Female"])
chest = st.selectbox("Chest Pain", ["None", "Light pain", "Moderate", "Typical"])
bp = st.number_input("Blood Pressure", value=120)
chol = st.number_input("Cholesterol", value=200)
hr = st.number_input("Maximum Heart Rate", value=150)
exercise = st.selectbox("Exercise", ["No", "Yes"])

if st.button("Predict"):
    data = {
        "age": age,
        "sex": sex,
        "chest_pain": chest,
        "blood_pressure": bp,
        "cholesterol": chol,
        "max_heart_rate": hr,
        "exercise": exercise,
    }
    r = requests.post(url + "/predict", json=data).json()

    if r["result"] == "Yes":
        st.error("Heart Disease: YES (chance " + str(r["chance"]) + "%)")
    else:
        st.success("Heart Disease: NO (chance " + str(r["chance"]) + "%)")
