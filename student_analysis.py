import numpy as np
import pandas as pd
import streamlit as st


st.set_page_config(page_title="Student Analytics Dashboard", layout="wide")
st.title("Student Analytics Dashboard")
st.markdown("-------")

@st.cache_data
def load_data():
  np.random.seed(42)
  student=[f"Student {i}" for i in range(1,51)]

  departments=np.random.choice(["CSE","EEE","Civil","BBA"],size=50)
  study_hour=np.random.randint(1,10,size=50)
  attendance=np.random.randint(60,100,size=50)

  CGPA=np.round(2.0 + (study_hour * 0.15) + (attendance *0.0) + np.random.normal(0,0.1,50) , 2)
  CGPA=np.clip(CGPA , 2.0 , 4.0)

 
  df=pd.DataFrame({
    "Student Name": student,
    "Department": departments,
    "Study Hours": study_hour,
    "Attendance(%)": attendance,
    "CGPA": CGPA
  })

  return df

df=load_data()

st.sidebar.header("Filter Options")
selected_dept= st.sidebar.multiselect(
  "Select Department:",
  options=df["Department"].unique(),
  default=df["Department"].unique()
)

filtered_df=df[df["Department"].isin(selected_dept)]

if filtered_df.empty:
  st.warning("Please select at least one deparment from the sidebar to view analysis")
else:
  col1,col2,col3=st.columns(3)

  with col1:
    st.metric(label="Total Student", value=len(filtered_df))

  with col2:
    st.metric(label="Average CGPA", value=f"{filtered_df['CGPA'].mean().round(2)} / 4.00")

  with col3:
    st.metric(label="Average Study Hours", value=f"{filtered_df['Study Hours'].mean().round(1)} hrs/day")

  graph_col1,graph_col2 = st.columns(2)


  with graph_col1:
    st.subheader("Study Hours vs CGPA (Scatter Chart)")
    st.scatter_chart(
      data=filtered_df,
      x="Study Hours",
      y="CGPA",
      color="Department"
    )

  with graph_col2:
    st.subheader("Average CGPA by Department (Bar Chart)")
    avg_cgpa_dept= filtered_df.groupby("Department")["CGPA"].mean().reset_index()

    st.bar_chart(
      data=avg_cgpa_dept,
      x="Department",
      y="CGPA",
      color="Department"
    )

  st.subheader("📋 Student Data Table")
  st.dataframe(filtered_df,use_container_width=True)