import streamlit as st
import pandas as pd
from lifelines import KaplanMeierFitter
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Kaplan–Meier Dashboard", layout="centered")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data_clinical.tsv", sep="\t")
    df = df.rename(columns={"Overall Survival (Months)": "survival_months", "Overall Survival Status": "survival_status", "Sex": "sex"})
    df['event'] = df['survival_status'].apply(lambda x: 1 if "DECEASED" in str(x) else 0)
    return df[['Patient ID', 'survival_months', 'event', 'sex', 'Oncotree Code']].dropna()

df = load_data()

# Sidebar filters
st.sidebar.header("Filter Patients")
selected_sex = st.sidebar.selectbox("Select Sex", options=["All"] + sorted(df["sex"].dropna().unique()))
selected_mutation = st.sidebar.selectbox("Select Mutation Code", options=["All"] + sorted(df["Oncotree Code"].dropna().unique()))

# Filter logic
filtered_df = df.copy()
if selected_sex != "All":
    filtered_df = filtered_df[filtered_df["sex"] == selected_sex]
if selected_mutation != "All":
    filtered_df = filtered_df[filtered_df["Oncotree Code"] == selected_mutation]

# Plot
st.title("Kaplan–Meier Survival Curve")
if filtered_df.empty:
    st.warning("No data for selected filters.")
else:
    kmf = KaplanMeierFitter()
    kmf.fit(filtered_df['survival_months'], event_observed=filtered_df['event'])

    fig, ax = plt.subplots()
    kmf.plot_survival_function(ax=ax)
    ax.set_title("Kaplan–Meier Survival Curve")
    ax.set_xlabel("Months")
    ax.set_ylabel("Survival Probability")
    st.pyplot(fig)
