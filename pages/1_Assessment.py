import streamlit as st
from src.config import DEMO_NOTE, FEATURES
from src import database, predictor, readiness

st.title("Student assessment")
st.caption(DEMO_NOTE)
with st.form("student"):
    name = st.text_input("Full name")
    roll = st.text_input("Roll number")
    cols = st.columns(2)
    student = {}
    for i, (key, (label, low, high, default, *_)) in enumerate(FEATURES.items()):
        step = 0.1 if isinstance(low, float) else 1
        student[key] = cols[i % 2].number_input(label, low, high, default, step)
    student["backlogs"] = st.number_input("Active backlogs", 0, 10, 0)
    submitted = st.form_submit_button("Assess my readiness", type="primary")

if submitted:
    if not name.strip() or not roll.strip():
        st.error("Enter your name and roll number.")
        st.stop()
    probability = predictor.predict(student)
    score, gaps, tips = readiness.analyse(student)
    database.save({**student, "name": name.strip(), "roll_no": roll.strip(),
                   "probability": probability, "readiness": score})
    a, b = st.columns(2)
    a.metric("Estimated placement probability (demo model)", f"{probability}%")
    b.metric("Career readiness score", f"{score}/100")
    st.progress(score / 100)
    st.subheader("Skill gap analysis")
    st.dataframe(gaps, hide_index=True)
    st.bar_chart(gaps.set_index("Skill")["Achieved %"], horizontal=True)
    st.subheader("Your recommendations, most important first")
    for tip in tips:
        st.markdown(f"- {tip}")
