import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")

@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

model = load_model()

st.title("🏠 California House Price Predictor")
st.write("Estimate the median house value of a neighborhood with a Random Forest model.")

PRESETS = {"Custom": (36.5, -119.5), "San Francisco": (37.77, -122.42), "Los Angeles": (34.05, -118.24),
           "San Diego": (32.72, -117.16), "Sacramento": (38.58, -121.49), "Fresno": (36.74, -119.79)}
city = st.selectbox("Location preset", list(PRESETS))
lat0, lon0 = PRESETS[city]

col1, col2 = st.columns(2)
income = col1.slider("Median income ($10,000s)", 0.5, 15.0, 4.0, 0.1)
age = col1.slider("House age (years)", 1, 52, 25)
rooms = col1.slider("Average rooms", 1.0, 10.0, 5.5, 0.1)
bedrooms = col2.slider("Average bedrooms", 0.5, 3.0, 1.1, 0.05)
population = col2.slider("Population", 3, 5000, 1500)
occupancy = col2.slider("Average occupancy", 1.0, 6.0, 3.0, 0.1)
lat = st.slider("Latitude", 32.5, 42.0, float(lat0), 0.01)
lon = st.slider("Longitude", -124.4, -114.3, float(lon0), 0.01)

columns = ["MedInc", "HouseAge", "AveRooms", "AveBedrms", "Population", "AveOccup", "Latitude", "Longitude"]
features = pd.DataFrame([[income, age, rooms, bedrooms, population, occupancy, lat, lon]], columns=columns)
price = model.predict(features)[0] * 100000

st.metric("Estimated median house value", f"${price:,.0f}")
st.caption("Trained on 1990 California census data. Estimates describe a typical home in the area, not today's market price.")
