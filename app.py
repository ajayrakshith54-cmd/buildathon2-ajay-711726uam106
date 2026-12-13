"""A simple BMI calculator built with Streamlit."""

from datetime import datetime

import streamlit as st

from bmi_calculator.calculations import (
    bmi_category,
    calculate_bmi,
    healthy_weight_range,
)


st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(160deg, #f5f8ff 0%, #ffffff 48%, #effaf6 100%);
    }
    .block-container {
        max-width: 820px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }
    [data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e6ebf2;
        border-radius: 14px;
        padding: 1rem 1.2rem;
        box-shadow: 0 4px 16px rgba(32, 54, 86, 0.05);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("⚖️ BMI Calculator")
st.caption("A simple way to understand your Body Mass Index.")
st.write(
    "Enter your height and weight to calculate your BMI and see its "
    "standard adult category."
)

unit_system = st.radio(
    "Choose your units",
    ("Metric (kg, cm)", "Imperial (lb, ft/in)"),
    horizontal=True,
)

with st.form("bmi_form"):
    if unit_system == "Metric (kg, cm)":
        weight = st.number_input(
            "Weight (kg)",
            min_value=1.0,
            max_value=500.0,
            value=65.0,
            step=0.5,
        )
        height_cm = st.number_input(
            "Height (cm)",
            min_value=50.0,
            max_value=250.0,
            value=170.0,
            step=0.5,
        )
        weight_kg = weight
    else:
        weight = st.number_input(
            "Weight (lb)",
            min_value=2.0,
            max_value=1100.0,
            value=143.0,
            step=1.0,
        )
        height_feet = st.number_input(
            "Height (feet)",
            min_value=1,
            max_value=8,
            value=5,
            step=1,
        )
        height_inches = st.number_input(
            "Additional inches",
            min_value=0.0,
            max_value=11.9,
            value=7.0,
            step=0.1,
        )
        weight_kg = weight * 0.45359237
        height_cm = (height_feet * 12 + height_inches) * 2.54

    submitted = st.form_submit_button(
        "Calculate my BMI",
        type="primary",
        use_container_width=True,
    )

if "bmi_history" not in st.session_state:
    st.session_state.bmi_history = []

if submitted:
    bmi = calculate_bmi(weight_kg, height_cm)
    result = {
        "bmi": bmi,
        "category": bmi_category(bmi),
        "height_cm": height_cm,
        "weight_kg": weight_kg,
    }
    st.session_state.latest_result = result
    st.session_state.bmi_history.append(
        {
            "date": datetime.now().strftime("%b %d, %I:%M %p"),
            "bmi": bmi,
        }
    )

if "latest_result" in st.session_state:
    result = st.session_state.latest_result
    low_kg, high_kg = healthy_weight_range(result["height_cm"])
    if unit_system == "Metric (kg, cm)":
        healthy_range = f"{low_kg:.1f}–{high_kg:.1f} kg"
    else:
        healthy_range = f"{low_kg / 0.45359237:.1f}–{high_kg / 0.45359237:.1f} lb"

    st.divider()
    st.subheader("Your result")
    result_col, category_col = st.columns(2)
    result_col.metric("Body Mass Index", f"{result['bmi']:.1f}")
    category_col.metric("Adult category", result["category"])
    st.info(f"Estimated healthy-weight range for your height: **{healthy_range}**")

    st.caption(
        "BMI is a general screening measure, not a diagnosis. It does not "
        "account for factors such as age, pregnancy, or muscle mass."
    )

if st.session_state.bmi_history:
    st.divider()
    st.subheader("Your session history")
    st.caption("This history stays in this browser session and is not saved.")
    st.line_chart(
        {"BMI": [entry["bmi"] for entry in st.session_state.bmi_history]},
        y_label="BMI",
    )
    for entry in reversed(st.session_state.bmi_history):
        st.write(f"**{entry['date']}** · BMI {entry['bmi']:.1f}")

with st.expander("How BMI is calculated"):
    st.write("BMI = weight in kilograms ÷ (height in meters × height in meters).")
    st.write(
        "The categories shown are intended for adults. BMI interpretation "
        "differs for children and teenagers."
    )
