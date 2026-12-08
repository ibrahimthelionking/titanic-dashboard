import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Titanic Dashboard", layout="wide")
st.title("🚢 Titanic Data Explorer")
st.markdown("Explore the demographics and survival rates of the Titanic passengers.")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("titanic_cleaned.csv")

df = load_data()

# Sidebar Filters
st.sidebar.header("Filter Options")
selected_class = st.sidebar.multiselect("Passenger Class", options=df['Pclass'].unique(), default=df['Pclass'].unique())
selected_sex = st.sidebar.multiselect("Sex", options=df['Sex'].unique(), default=df['Sex'].unique())

# Filter data
filtered_df = df[(df['Pclass'].isin(selected_class)) & (df['Sex'].isin(selected_sex))]

if filtered_df.empty:
    st.warning("No data matches your filters.")
else:
    # Key Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Passengers", len(filtered_df))
    col2.metric("Survival Rate", f"{(filtered_df['Survived'].mean() * 100):.1f}%")
    col3.metric("Average Age", f"{filtered_df['Age'].mean():.1f} yrs")
    
    st.divider()

    # Charts
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Survival by Sex")
        fig1, ax1 = plt.subplots()
        sns.countplot(data=filtered_df, x='Sex', hue='Survived', palette='Set2', ax=ax1)
        ax1.set_title("Survival Count by Sex")
        st.pyplot(fig1)

    with col_chart2:
        st.subheader("Age Distribution")
        fig2, ax2 = plt.subplots()
        sns.histplot(data=filtered_df, x='Age', hue='Survived', kde=True, bins=20, palette='Set1', ax=ax2)
        ax2.set_title("Age Distribution by Survival")
        st.pyplot(fig2)

    st.subheader("Fare vs Age")
    fig3, ax3 = plt.subplots(figsize=(10, 4))
    sns.scatterplot(data=filtered_df, x='Age', y='Fare', hue='Pclass', style='Survived', palette='viridis', ax=ax3)
    st.pyplot(fig3)
