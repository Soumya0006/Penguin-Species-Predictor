<div align="center">

# 🐧 Penguin Species Predictor

**An end-to-end machine learning project that predicts penguin species from body measurements, deployed as an interactive Streamlit web app.**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Decision%20Tree-orange?logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly&logoColor=white)
![Accuracy](https://img.shields.io/badge/Accuracy-95.52%25-brightgreen)

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Demo Video](#-demo-video)
- [Key Features](#-key-features)
- [Project Structure](#-project-structure)
- [Explore the Files](#-explore-the-files)
- [Model Details](#-model-details)
- [Installation & Usage](#-installation--usage)
- [Tech Stack](#-tech-stack)
- [Notes](#-notes)
- [Contact](#-contact)

---

## 📖 Overview

This project classifies penguins into one of three species — **Adelie**, **Chinstrap**, or **Gentoo** — using four physical measurements. A Decision Tree classifier is trained on the Palmer Penguins dataset and served through a clean, interactive Streamlit dashboard where users can adjust measurements, get instant predictions, and explore the data visually.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🔮 **Instant Prediction** | Predicts species from bill length, bill depth, flipper length, and body mass |
| 📊 **Confidence Score** | Displays the model's top prediction probability |
| 📉 **Probability Chart** | Bar chart showing the score for every species |
| 🎚️ **Dynamic Sliders** | Input ranges are generated from the real dataset |
| 📈 **Data Exploration** | Species distribution donut chart and bill length vs. depth scatter plot |
| 🎨 **Custom UI** | Wide layout, styled metric cards, and an informative sidebar |

---

## 🎥 Demo Video

A short walkthrough of the app: adjusting measurements, running predictions, and exploring the charts.

https://github.com/user-attachments/assets/21a77fe1-5b74-4b84-ba25-98eb3095d336

> 📺 Video not loading? [**Watch / download the demo**](./demo/penguin_demo.mp4)

---

## 📁 Project Structure

```text
Penguin-Species-Predictor/
│
├── 📓 Penguin_Species_Predictor.ipynb   # Model training, evaluation & app file generation
├── 🐍 PenguinPredictorApp.py            # Streamlit web application
├── 🧠 penguin_model.pkl                 # Trained Decision Tree model (joblib)
├── 🎥 demo/penguin_demo.mp4             # App demo video
└── 📄 README.md                         # Project documentation
```

| File | Purpose |
|---|---|
| `Penguin_Species_Predictor.ipynb` | Loads and cleans the dataset, trains and evaluates the model, saves it as a `.pkl` file, and writes the Streamlit app file |
| `PenguinPredictorApp.py` | Loads the saved model and dataset, renders the UI, handles predictions, and displays charts |
| `penguin_model.pkl` | Serialized trained model used by the app at runtime |

---

## 🔎 Explore the Files

Click any file below to open it directly on GitHub. Jupyter notebooks are rendered automatically, so you can read the code and outputs in your browser without installing anything.

| File | Click to View | What You'll See |
|---|---|---|
| 📓 Notebook | [**Penguin_Species_Predictor.ipynb**](./Penguin_Species_Predictor.ipynb) | Training code, accuracy, classification report |
| 🐍 Web App | [**PenguinPredictorApp.py**](./PenguinPredictorApp.py) | Streamlit app source code |
| 🧠 Model | [**penguin_model.pkl**](./penguin_model.pkl) | Trained model file (binary, download only) |

---

## 🧠 Model Details

| Item | Details |
|---|---|
| **Dataset** | Palmer Penguins (`seaborn.load_dataset("penguins")`) |
| **Preprocessing** | Rows with missing values removed |
| **Features** | `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`, `body_mass_g` |
| **Target** | `species` (Adelie, Chinstrap, Gentoo) |
| **Algorithm** | `DecisionTreeClassifier(random_state=42)` |
| **Data Split** | 80% train / 20% test (stratified, `random_state=42`) |
| **Model Persistence** | `joblib` → `penguin_model.pkl` |

### 📊 Performance (Test Set — 67 samples)

**Overall Accuracy: 95.52%**

| Species | Precision | Recall | F1-Score | Support |
|---|:---:|:---:|:---:|:---:|
| Adelie | 0.97 | 0.97 | 0.97 | 29 |
| Chinstrap | 0.88 | 1.00 | 0.93 | 14 |
| Gentoo | 1.00 | 0.92 | 0.96 | 24 |
| **Macro Avg** | 0.95 | 0.96 | 0.95 | 67 |
| **Weighted Avg** | 0.96 | 0.96 | 0.96 | 67 |

---

## 🚀 Installation & Usage

**1. Clone the repository**

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

**2. Install dependencies**

```bash
pip install streamlit pandas seaborn scikit-learn joblib plotly
```

**3. (Optional) Retrain the model**

```bash
jupyter notebook Penguin_Species_Predictor.ipynb
```

Run all cells to regenerate `penguin_model.pkl` and `PenguinPredictorApp.py`.

**4. Launch the app**

```bash
streamlit run PenguinPredictorApp.py
```

The app opens at `http://localhost:8501`.

### How to Use

1. Set the four measurements using the sliders.
2. Click **🔮 Predict Penguin Species**.
3. Review the predicted species, confidence score, and probability chart.
4. Scroll down to explore the dataset visualizations.

---

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python |
| Machine Learning | Scikit-learn (Decision Tree) |
| Data Handling | Pandas, Seaborn |
| Visualization | Plotly |
| Web Framework | Streamlit |
| Model Serialization | Joblib |

---

## ⚠️ Notes

- The dataset is downloaded by Seaborn on first use, so an internet connection is required initially.
- Keep `penguin_model.pkl` in the same directory as `PenguinPredictorApp.py`.
- Use the same Scikit-learn version for loading the model as was used for training to avoid compatibility warnings.
- Decision Tree probabilities reflect the class distribution at the leaf node and are not a guarantee of real-world certainty.

---

## 📬 Contact

Have questions, feedback, or collaboration ideas? Feel free to reach out.

| Platform | Link |
|---|---|
| 👤 **Name** | `Soumya Ranjan Das` |
| 💼 **LinkedIn** | [linkedin.com](https://www.linkedin.com/in/soumya-ranjan-das-660a1140b/) |
| 📧 **Email** | [email.Com](mailto:sd5916111@gmail.com) |
| 🐙 **GitHub** | [github.com](https://github.com/https://github.com/Soumya0006) |

---

<div align="center">

⭐ If you found this project useful, consider giving it a star!

</div>
