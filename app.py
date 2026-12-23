import streamlit as st
from src.config import DEMO_NOTE
from src.database import history

st.set_page_config(page_title="CareerTrack", page_icon="🎓", layout="wide")
st.title("🎓 CareerTrack")
st.subheader("Know where you stand before placement season")
st.write("Enter your academics and skills to get a placement estimate, a readiness score "
         "and a plan for closing your skill gaps.")
a, b, c = st.columns(3)
a.markdown("#### 1. Assess\nFill in the student details form.")
b.markdown("#### 2. Understand\nSee your prediction, score and gaps.")
c.markdown("#### 3. Improve\nFollow the advice and track your history.")
st.page_link("pages/1_Assessment.py", label="Start your assessment", icon="📝")
st.metric("Assessments saved", len(history()))
st.info(DEMO_NOTE)
