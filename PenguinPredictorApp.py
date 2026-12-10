import streamlit as st
import pandas as pd
import seaborn as sns
import joblib
import plotly.express as px

# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Penguin Species Predictor",
    page_icon="🐧",
    layout="wide"
)

# --------------------------------
# Custom CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F8FC;
}

.main-title {
    font-size: 38px;
    font-weight: bold;
    color: #153B50;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #526777;
    font-size: 17px;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# Load Model and Dataset
# --------------------------------

@st.cache_resource
def load_model():
    return joblib.load("penguin_model.pkl")

@st.cache_data
def load_data():
    return sns.load_dataset("penguins").dropna()

model = load_model()
df = load_data()

# --------------------------------
# Header
# --------------------------------

st.markdown(
    '<div class="main-title">🐧 Penguin Species Predictor</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover penguin species using Machine Learning</div>',
    unsafe_allow_html=True
)

st.write("")

# --------------------------------
# Sidebar
# --------------------------------

st.sidebar.title("🐧 About Project")

st.sidebar.write(
    "This application predicts penguin species "
    "using a Decision Tree Machine Learning model."
)

st.sidebar.markdown("---")

st.sidebar.subheader("Available Species")

st.sidebar.write("🐧 Adelie")
st.sidebar.write("🐧 Chinstrap")
st.sidebar.write("🐧 Gentoo")

st.sidebar.markdown("---")

st.sidebar.caption("Built with Python, Scikit-learn and Streamlit")

# --------------------------------
# Dataset Overview
# --------------------------------

st.subheader("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Penguins", len(df))

with col2:
    st.metric("Total Species", df["species"].nunique())

with col3:
    st.metric("Features Used", 4)

st.markdown("---")

# --------------------------------
# Prediction Section
# --------------------------------

st.subheader("🔍 Predict Penguin Species")

st.write(
    "Adjust the measurements below to predict the penguin species."
)

# Get measurement ranges from dataset

features = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g"
]

col1, col2 = st.columns(2)

with col1:

    bill_length = st.slider(
        "Bill Length (mm)",
        float(df["bill_length_mm"].min()),
        float(df["bill_length_mm"].max()),
        float(df["bill_length_mm"].median()),
        step=0.1
    )

    bill_depth = st.slider(
        "Bill Depth (mm)",
        float(df["bill_depth_mm"].min()),
        float(df["bill_depth_mm"].max()),
        float(df["bill_depth_mm"].median()),
        step=0.1
    )

with col2:

    flipper_length = st.slider(
        "Flipper Length (mm)",
        int(df["flipper_length_mm"].min()),
        int(df["flipper_length_mm"].max()),
        int(df["flipper_length_mm"].median())
    )

    body_mass = st.slider(
        "Body Mass (g)",
        int(df["body_mass_g"].min()),
        int(df["body_mass_g"].max()),
        int(df["body_mass_g"].median()),
        step=50
    )

# --------------------------------
# Prediction Button
# --------------------------------

st.write("")

if st.button("🔮 Predict Penguin Species", use_container_width=True):

    input_data = pd.DataFrame(
        [[bill_length, bill_depth, flipper_length, body_mass]],
        columns=features
    )

    prediction = model.predict(input_data)

    probabilities = model.predict_proba(input_data)

    predicted_species = prediction[0]

    confidence = probabilities.max() * 100

    st.markdown("---")

    st.subheader("🎯 Prediction Result")

    result_col1, result_col2 = st.columns(2)

    with result_col1:

        st.success(
            f"Predicted Species: {predicted_species}"
        )

    with result_col2:

        st.metric(
            "Model Confidence Score",
            f"{confidence:.2f}%"
        )

    st.write("Species Prediction Scores")

    probability_df = pd.DataFrame({
        "Species": model.classes_,
        "Score": probabilities[0] * 100
    })

    fig = px.bar(
        probability_df,
        x="Species",
        y="Score",
        color="Species",
        title="Prediction Score by Species",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Note: These scores are Decision Tree prediction "
        "probabilities, not guaranteed real-world certainty."
    )

# --------------------------------
# Data Visualization Section
# --------------------------------

st.markdown("---")

st.subheader("📈 Penguin Data Visualization")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    species_count = df["species"].value_counts().reset_index()

    species_count.columns = ["Species", "Count"]

    fig1 = px.pie(
        species_count,
        names="Species",
        values="Count",
        title="Penguin Species Distribution",
        hole=0.4
    )

    st.plotly_chart(fig1, use_container_width=True)

with chart_col2:

    fig2 = px.scatter(
        df,
        x="bill_length_mm",
        y="bill_depth_mm",
        color="species",
        title="Bill Length vs Bill Depth",
        labels={
            "bill_length_mm": "Bill Length (mm)",
            "bill_depth_mm": "Bill Depth (mm)",
            "species": "Species"
        }
    )

    st.plotly_chart(fig2, use_container_width=True)

# --------------------------------
# Footer
# --------------------------------

st.markdown("---")

st.markdown(
    "<center>🐧 Penguin Species Prediction | "
    "Machine Learning Project</center>",
    unsafe_allow_html=True
)
