import streamlit as st
import requests

API_KEY = "5bf504005b3fbb19c8821cbbbf702199"

st.title("AI Weather-Based Crop Recommender")

# User Inputs
city = st.text_input("City", "Tallahassee")
state = st.text_input("State Code", "FL")
country = st.text_input("Country Code", "US")

season = st.selectbox("Season", ["summer", "winter", "rainy"])
soil = st.selectbox("Soil Type", ["clay", "sandy", "loamy", "red"])

# Button Action
if st.button("Get Crop Recommendation"):
    location = f"{city},{state},{country}"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        st.error("Location not found!")
    else:
        temperature = data["main"]["temp"]
        weather = data["weather"][0]["description"]

        st.subheader("Live Weather")
        st.write(f"Temperature: {temperature}°C")
        st.write(f"Condition: {weather}")

        crops = []

        # Temperature Rules
        if temperature > 30:
            crops.extend(["Millet", "Groundnut", "Cotton", "Sorghum"])
        elif 20 <= temperature <= 30:
            crops.extend(["Maize", "Sugarcane", "Banana"])
        else:
            crops.extend(["Wheat", "Mustard", "Barley"])

        # Seasonal Rules
        if season == "summer":
            crops.extend(["Millet", "Maize", "Sunflower"])
        elif season == "winter":
            crops.extend(["Wheat", "Carrot", "Peas"])
        elif season == "rainy":
            crops.extend(["Rice", "Sugarcane", "Cotton"])

        # Soil Rules
        if soil == "clay":
            crops.extend(["Rice", "Wheat"])
        elif soil == "sandy":
            crops.extend(["Groundnut", "Millet", "Watermelon"])
        elif soil == "loamy":
            crops.extend(["Tomato", "Potato", "Sugarcane"])
        elif soil == "red":
            crops.extend(["Cotton", "Millet", "Pulses"])

        # Remove duplicates
        crops = list(set(crops))

        st.subheader("Recommended Crops")
        st.success(", ".join(crops))
