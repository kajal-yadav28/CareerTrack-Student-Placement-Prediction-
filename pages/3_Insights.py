import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from src.config import DATA_PATH, DEMO_NOTE
from src.predictor import load_bundle

st.title("Dashboard")
st.warning(DEMO_NOTE)
bundle = load_bundle()
df = pd.read_csv(DATA_PATH)
a, b, c = st.columns(3)
a.metric("Demo records", len(df))
b.metric("Placed in demo data", f"{df.placed.mean():.0%}")
c.metric("Average CGPA", f"{df.cgpa.mean():.2f}")


def show(title, draw):
    st.subheader(title)
    fig, ax = plt.subplots(figsize=(7, 4))
    draw(ax)
    st.pyplot(fig)
    plt.close(fig)


left, right = st.columns(2)
with left:
    show("CGPA by outcome (0 = not placed)", lambda ax: sns.boxplot(df, x="placed", y="cgpa", ax=ax))
    show("Correlation", lambda ax: sns.heatmap(df.corr(), cmap="coolwarm", center=0, ax=ax))
with right:
    show("Placement rate by internships", lambda ax: sns.barplot(df, x="internships", y="placed", ax=ax))
    show(f"Confusion matrix: {bundle['name']}", lambda ax: sns.heatmap(
        bundle["results"][bundle["name"]]["Confusion"], annot=True, fmt="d", ax=ax)
        .set(xlabel="Predicted", ylabel="Actual"))
st.subheader("Model comparison on demo test data")
st.dataframe(pd.DataFrame(bundle["results"]).T[["Accuracy", "F1"]].astype(float).round(3))
