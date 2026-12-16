
import streamlit as st
import pandas as pd
import pickle
import base64
from pathlib import Path
from datetime import datetime

# ------------------------------------
# 1. PAGE CONFIGURATION
# ------------------------------------

st.set_page_config(
    page_title="Machine Failure Prediction",
    page_icon="⚙️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

# ------------------------------------
# 2. BACKGROUND IMAGE
# ------------------------------------

image_path = BASE_DIR / "factory_bg.jpg"

with open(image_path, "rb") as f:
    encoded_image = base64.b64encode(f.read()).decode()


# ------------------------------------
# 3. CUSTOM CSS
# ------------------------------------

st.markdown(f"""
<style>

.stApp {{
    background-image:
    linear-gradient(
        rgba(3,15,30,0.82),
        rgba(3,15,30,0.90)
    ),
    url("data:image/jpeg;base64,{encoded_image}");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}}

.block-container {{
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}}

h1, h2, h3, p, label {{
    color: white !important;
}}

/* Main Heading */

.main-title {{
    text-align: center;
    color: white;
    font-size: 42px;
    font-weight: bold;
    margin-bottom: 30px;
}}

/* Tabs */

button[data-baseweb="tab"] {{
    color: white !important;
    font-size: 17px;
    font-weight: bold;
}}

/* Input Container */

[data-testid="stVerticalBlockBorderWrapper"] {{
    background: rgba(15,43,70,0.75);
    border: 1px solid rgba(80,180,255,0.4);
    border-radius: 15px;
    padding: 15px;
}}

/* Predict Button */

div.stFormSubmitButton > button {{
    background: linear-gradient(90deg,#00A8FF,#6555FF);
    color: white;
    border: none;
    border-radius: 12px;
    height: 55px;
    font-size: 18px;
    font-weight: bold;
    width: 100%;
}}

/* Prediction Result Text - Black */

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {{
    color: #111111 !important;
}}

/* Metric Cards */

[data-testid="stMetric"] {{
    background: rgba(10,60,85,0.85);
    padding: 15px;
    border-radius: 12px;
}}

</style>
""", unsafe_allow_html=True)


# ------------------------------------
# 4. LOAD RANDOM FOREST MODEL
# ------------------------------------

model_path = BASE_DIR / "random_forest_model.pkl"

with open(model_path, "rb") as f:
    saved_model = pickle.load(f)

if isinstance(saved_model, dict):

    model = saved_model["model"]
    feature_columns = saved_model["columns"]

else:

    model = saved_model
    feature_columns = list(model.feature_names_in_)


# ------------------------------------
# 5. SESSION STATE
# ------------------------------------

if "prediction_history" not in st.session_state:

    st.session_state.prediction_history = []


# ------------------------------------
# 6. MAIN HEADING
# ------------------------------------

st.markdown("""
<h1 class="main-title">
MACHINE FAILURE PREDICTION
</h1>
""", unsafe_allow_html=True)


# ------------------------------------
# 7. CREATE TWO TABS
# ------------------------------------

tab1, tab2 = st.tabs([
    "🔮 Predict Machine",
    "📊 Prediction History"
])


# ====================================
# TAB 1 - PREDICT MACHINE
# ====================================

with tab1:

    st.markdown(
        "<h3 style='text-align:center;'>"
        "ENTER MACHINE DETAILS"
        "</h3>",
        unsafe_allow_html=True
    )

    with st.form("machine_form"):

        col1, col2 = st.columns(2)

        with col1:

            machine_type = st.selectbox(
                "Machine Type",
                ["L", "M", "H"],
                key="machine_type"
            )

            air_temp = st.number_input(
                "Air Temperature [K]",
                min_value=250.0,
                max_value=350.0,
                value=300.0
            )

            process_temp = st.number_input(
                "Process Temperature [K]",
                min_value=250.0,
                max_value=400.0,
                value=310.0
            )

        with col2:

            rotational_speed = st.number_input(
                "Rotational Speed [rpm]",
                min_value=0,
                max_value=5000,
                value=1500
            )

            torque = st.number_input(
                "Torque [Nm]",
                min_value=0.0,
                max_value=100.0,
                value=40.0
            )

            tool_wear = st.number_input(
                "Tool Wear [min]",
                min_value=0,
                max_value=300,
                value=100
            )

        st.write("")

        left, center, right = st.columns([1, 2, 1])

        with center:

            predict = st.form_submit_button(
                "⚡ PREDICT FAILURE",
                use_container_width=True
            )


    # --------------------------------
    # 8. PREDICTION
    # --------------------------------

    if predict:

        input_values = {

            "Air temperature [K]": air_temp,

            "Process temperature [K]": process_temp,

            "Rotational speed [rpm]": rotational_speed,

            "Torque [Nm]": torque,

            "Tool wear [min]": tool_wear,

            "Type_H": 1 if machine_type == "H" else 0,

            "Type_L": 1 if machine_type == "L" else 0,

            "Type_M": 1 if machine_type == "M" else 0

        }

        input_data = pd.DataFrame(
            [[input_values.get(c, 0) for c in feature_columns]],
            columns=feature_columns
        )

        prediction = model.predict(input_data)[0]


        # --------------------------------
        # RESULT
        # --------------------------------

        if prediction == 1:

            result = "Machine Failure"

        else:

            result = "No Failure"


        # --------------------------------
        # SAVE PREDICTION HISTORY
        # --------------------------------

        record = {

            "Date & Time": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "Machine Type": machine_type,

            "Air Temperature": air_temp,

            "Process Temperature": process_temp,

            "Rotational Speed": rotational_speed,

            "Torque": torque,

            "Tool Wear": tool_wear,

            "Prediction": result

        }

        st.session_state.prediction_history.append(record)


        # --------------------------------
        # DISPLAY RESULT
        # --------------------------------

        st.write("---")

        st.markdown(
            "<h2 style='text-align:center;'>"
            "📊 PREDICTION RESULT"
            "</h2>",
            unsafe_allow_html=True
        )

        if prediction == 1:

            st.error(
                "⚠️ MACHINE FAILURE PREDICTED!"
            )

            st.warning(
                "Possible machine failure detected. "
                "Inspection and maintenance are recommended."
            )

        else:

            st.success(
                "✅ NO MACHINE FAILURE PREDICTED"
            )

            st.info(
                "The model predicts normal machine operation."
            )


# ====================================
# TAB 2 - PREDICTION HISTORY
# ====================================

with tab2:

    st.markdown(
        "<h2 style='text-align:center;'>"
        "📊 PREDICTION HISTORY"
        "</h2>",
        unsafe_allow_html=True
    )

    history = st.session_state.prediction_history

    if len(history) > 0:

        history_df = pd.DataFrame(history)


        # --------------------------------
        # SUMMARY
        # --------------------------------

        total = len(history_df)

        failures = (
            history_df["Prediction"] == "Machine Failure"
        ).sum()

        normal = (
            history_df["Prediction"] == "No Failure"
        ).sum()


        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Predictions",
            total
        )

        col2.metric(
            "Failure Detected",
            int(failures)
        )

        col3.metric(
            "Normal Machines",
            int(normal)
        )


        st.write("---")

        st.subheader("📋 All Prediction Records")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )


        # --------------------------------
        # DOWNLOAD CSV
        # --------------------------------

        csv = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ DOWNLOAD PREDICTION HISTORY",
            data=csv,
            file_name="machine_prediction_history.csv",
            mime="text/csv"
        )


        # --------------------------------
        # CLEAR HISTORY
        # --------------------------------

        if st.button("🗑️ CLEAR HISTORY"):

            st.session_state.prediction_history = []

            st.rerun()


    else:

        st.info(
            "No prediction history available. "
            "Please make your first machine prediction."
        )

