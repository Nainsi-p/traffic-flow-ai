import streamlit as st
import pandas as pd
import numpy as np
import joblib
import folium
from streamlit_folium import st_folium
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="Smart Traffic Insights", layout="wide")

st.title("🚦 Smart Traffic Insights for Indian Cities")
st.write("AI-powered traffic predictions and insights for Citizens, Delivery Services, and City Officials.")

# ---------------- Sidebar Mode Selection ----------------
mode = st.sidebar.radio(
    "Select User Mode",
    ["Citizen", "Delivery Service", "City Official"]
)

uploaded_file = st.sidebar.file_uploader("Upload Traffic Dataset (CSV)", type=["csv"])

# ---------------- Load Data ----------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("📊 Dataset Preview")
    st.write(df.head())

    # Assume dataset has these columns (adjust names if needed)
    expected_cols = ["hour", "day_of_week", "traffic_volume", "lat", "lon", "travel_time"]

    if not all(col in df.columns for col in expected_cols):
        st.error(f"Dataset must contain columns: {expected_cols}")
    else:
        # ---------------- Model Training ----------------
        if st.sidebar.button("Train Model"):
            X = df[["hour", "day_of_week", "traffic_volume"]]
            y = df["travel_time"]

            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

            model = RandomForestRegressor(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)

            preds = model.predict(X_test)
            mae = np.mean(abs(preds - y_test))

            st.success(f"✅ Model trained. MAE = {mae:.2f} minutes")
            joblib.dump(model, "model.joblib")

        # Load trained model
        try:
            model = joblib.load("model.joblib")
        except:
            model = None

        # ---------------- Mode Features ----------------
        if model:
            if mode == "Citizen":
                st.subheader("🚗 Predict Your Commute Time")
                hour = st.slider("Hour of Day", 0, 23, 9)
                day = st.selectbox("Day of Week", range(7))
                traffic = st.number_input("Traffic Volume", min_value=0, value=100)

                input_df = pd.DataFrame([[hour, day, traffic]], columns=["hour", "day_of_week", "traffic_volume"])
                prediction = model.predict(input_df)[0]

                st.info(f"⏱ Expected Travel Time: {prediction:.2f} minutes")

                # Best time recommender
                st.subheader("⏰ Best Time to Travel (Same Day)")
                hours = list(range(24))
                times = [model.predict([[h, day, traffic]])[0] for h in hours]

                fig, ax = plt.subplots()
                ax.plot(hours, times, marker="o")
                ax.set_xlabel("Hour of Day")
                ax.set_ylabel("Predicted Travel Time (min)")
                ax.set_title("Best Travel Time")
                st.pyplot(fig)

            elif mode == "Delivery Service":
                st.subheader("📦 Delivery Route Optimization")
                st.write("This mode helps delivery services plan trips during low-traffic hours.")

                day = st.selectbox("Day of Week", range(7))
                traffic = st.number_input("Traffic Volume", min_value=0, value=200)

                hours = list(range(24))
                times = [model.predict([[h, day, traffic]])[0] for h in hours]

                best_hour = hours[np.argmin(times)]
                st.success(f"🚀 Best Delivery Window: {best_hour}:00 hrs (Expected Time: {min(times):.2f} min)")

            elif mode == "City Official":
                st.subheader("🏙 City-Wide Congestion Heatmap")

                # Simple congestion map using lat/lon
                m = folium.Map(location=[df["lat"].mean(), df["lon"].mean()], zoom_start=12)

                for _, row in df.sample(min(200, len(df))).iterrows():
                    folium.CircleMarker(
                        location=[row["lat"], row["lon"]],
                        radius=5,
                        popup=f"Traffic: {row['traffic_volume']}, Time: {row['travel_time']}",
                        color="red" if row["traffic_volume"] > df["traffic_volume"].mean() else "green",
                        fill=True,
                        fill_opacity=0.6
                    ).add_to(m)

                st_folium(m, width=700, height=500)

                # Green traffic score
                avg_time = df["travel_time"].mean()
                optimized_time = df["travel_time"].min()
                saved = avg_time - optimized_time
                fuel_saved = saved * 0.05  # approx 0.05L fuel per min saved
                co2_reduction = fuel_saved * 2.31  # kg CO₂ per liter

                st.subheader("🌱 Sustainability Impact")
                st.write(f"Avg fuel saved per trip: {fuel_saved:.2f} L")
                st.write(f"CO₂ reduction: {co2_reduction:.2f} kg")
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import folium
from streamlit_folium import st_folium
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="Smart Traffic Insights", layout="wide")

st.title("🚦 Smart Traffic Insights for Indian Cities")
st.write("AI-powered traffic predictions and insights for Citizens, Delivery Services, and City Officials.")

# ---------------- Sidebar Mode Selection ----------------
mode = st.sidebar.radio(
    "Select User Mode",
    ["Citizen", "Delivery Service", "City Official"]
)

uploaded_file = st.sidebar.file_uploader("Upload Traffic Dataset (CSV)", type=["csv"])

# ---------------- Load Data ----------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("📊 Dataset Preview")
    st.write(df.head())

    # Assume dataset has these columns (adjust names if needed)
    expected_cols = ["hour", "day_of_week", "traffic_volume", "lat", "lon", "travel_time"]

    if not all(col in df.columns for col in expected_cols):
        st.error(f"Dataset must contain columns: {expected_cols}")
    else:
        # ---------------- Model Training ----------------
        if st.sidebar.button("Train Model"):
            X = df[["hour", "day_of_week", "traffic_volume"]]
            y = df["travel_time"]

            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

            model = RandomForestRegressor(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)

            preds = model.predict(X_test)
            mae = np.mean(abs(preds - y_test))

            st.success(f"✅ Model trained. MAE = {mae:.2f} minutes")
            joblib.dump(model, "model.joblib")

        # Load trained model
        try:
            model = joblib.load("model.joblib")
        except:
            model = None

        # ---------------- Mode Features ----------------
        if model:
            if mode == "Citizen":
                st.subheader("🚗 Predict Your Commute Time")
                hour = st.slider("Hour of Day", 0, 23, 9)
                day = st.selectbox("Day of Week", range(7))
                traffic = st.number_input("Traffic Volume", min_value=0, value=100)

                input_df = pd.DataFrame([[hour, day, traffic]], columns=["hour", "day_of_week", "traffic_volume"])
                prediction = model.predict(input_df)[0]

                st.info(f"⏱ Expected Travel Time: {prediction:.2f} minutes")

                # Best time recommender
                st.subheader("⏰ Best Time to Travel (Same Day)")
                hours = list(range(24))
                times = [model.predict([[h, day, traffic]])[0] for h in hours]

                fig, ax = plt.subplots()
                ax.plot(hours, times, marker="o")
                ax.set_xlabel("Hour of Day")
                ax.set_ylabel("Predicted Travel Time (min)")
                ax.set_title("Best Travel Time")
                st.pyplot(fig)

            elif mode == "Delivery Service":
                st.subheader("📦 Delivery Route Optimization")
                st.write("This mode helps delivery services plan trips during low-traffic hours.")

                day = st.selectbox("Day of Week", range(7))
                traffic = st.number_input("Traffic Volume", min_value=0, value=200)

                hours = list(range(24))
                times = [model.predict([[h, day, traffic]])[0] for h in hours]

                best_hour = hours[np.argmin(times)]
                st.success(f"🚀 Best Delivery Window: {best_hour}:00 hrs (Expected Time: {min(times):.2f} min)")

            elif mode == "City Official":
                st.subheader("🏙 City-Wide Congestion Heatmap")

                # Simple congestion map using lat/lon
                m = folium.Map(location=[df["lat"].mean(), df["lon"].mean()], zoom_start=12)

                for _, row in df.sample(min(200, len(df))).iterrows():
                    folium.CircleMarker(
                        location=[row["lat"], row["lon"]],
                        radius=5,
                        popup=f"Traffic: {row['traffic_volume']}, Time: {row['travel_time']}",
                        color="red" if row["traffic_volume"] > df["traffic_volume"].mean() else "green",
                        fill=True,
                        fill_opacity=0.6
                    ).add_to(m)

                st_folium(m, width=700, height=500)

                # Green traffic score
                avg_time = df["travel_time"].mean()
                optimized_time = df["travel_time"].min()
                saved = avg_time - optimized_time
                fuel_saved = saved * 0.05  # approx 0.05L fuel per min saved
                co2_reduction = fuel_saved * 2.31  # kg CO₂ per liter

                st.subheader("🌱 Sustainability Impact")
                st.write(f"Avg fuel saved per trip: {fuel_saved:.2f} L")
                st.write(f"CO₂ reduction: {co2_reduction:.2f} kg")
.
