import streamlit as st
from src.database import history

st.title("Assessment history")
df = history()
if df.empty:
    st.info("No records yet. Complete an assessment first.")
    st.stop()
roll = st.text_input("Search by roll number")
if roll:
    df = df[df.roll_no.str.contains(roll.strip(), case=False, regex=False)]
st.dataframe(df.drop(columns="id"), hide_index=True)
st.download_button("Download as CSV", df.to_csv(index=False), "history.csv")
if df.roll_no.nunique() == 1 and len(df) > 1:
    st.subheader("Progress over attempts")
    st.line_chart(df.sort_values("id")[["readiness", "probability"]].reset_index(drop=True))
