import streamlit as st
import math

st.title("🌳 EcoTurn Pro - Wood Lathe Optimizer")

# Inputs
job_id = st.text_input("Job ID")
operator = st.text_input("Operator Name")

wood_type = st.selectbox(
    "Wood Type",
    ["Teak", "Pine", "Oak", "Maple", "Cedar", "Other"]
)

initial_dia = st.number_input("Initial Diameter (mm)", min_value=0.0)
initial_len = st.number_input("Initial Length (mm)", min_value=0.0)

final_dia = st.number_input("Final Diameter (mm)", min_value=0.0)
final_len = st.number_input("Final Length (mm)", min_value=0.0)

cost = st.number_input("Wood Cost (₹ per cm³)", min_value=0.0)

# Button
if st.button("Calculate EcoTurn Report"):

    if final_dia > initial_dia or final_len > initial_len:
        st.error("Final dimensions cannot be greater than initial dimensions.")
    else:
        # Volume calculations
        initial_volume = math.pi * (initial_dia / 2) ** 2 * initial_len
        final_volume = math.pi * (final_dia / 2) ** 2 * final_len

        waste = initial_volume - final_volume

        initial_cm3 = initial_volume / 1000
        final_cm3 = final_volume / 1000
        waste_cm3 = waste / 1000

        utilization = (final_volume / initial_volume) * 100
        waste_percentage = 100 - utilization

        waste_cost = waste_cm3 * cost

        # RPM logic
        if initial_dia <= 50:
            rpm = 2500
        elif initial_dia <= 100:
            rpm = 1800
        elif initial_dia <= 150:
            rpm = 1200
        elif initial_dia <= 200:
            rpm = 800
        else:
            rpm = 500

        # Suggestion
        if waste_percentage > 40:
            suggestion = "Use a smaller wood blank."
        elif waste_percentage > 20:
            suggestion = "Optimize dimensions for better usage."
        else:
            suggestion = "Material usage is efficient."

        # Output report
        st.subheader("📊 EcoTurn Report")

        st.write("Job ID:", job_id)
        st.write("Operator:", operator)
        st.write("Wood Type:", wood_type)

        st.write("Initial Volume (cm³):", round(initial_cm3, 2))
        st.write("Final Volume (cm³):", round(final_cm3, 2))
        st.write("Waste Volume (cm³):", round(waste_cm3, 2))

        st.write("Material Utilization (%):", round(utilization, 2))
        st.write("Waste Percentage (%):", round(waste_percentage, 2))

        st.write("Recommended RPM:", rpm)
        st.write("Waste Cost (₹):", round(waste_cost, 2))

        st.success(suggestion)