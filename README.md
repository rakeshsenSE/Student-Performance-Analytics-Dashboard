# 📊 Student Performance Analytics Dashboard

A dynamic, interactive **Data-Driven Web Application** built using **Streamlit**, **Pandas**, and **NumPy**. This dashboard generates synthetic student data and provides deep insights into performance metrics, correlations between study habits and CGPA, and departmental comparisons.

## 🚀 Live Demo
🔗 **[Insert Your Streamlit Live Link Here:https://student-performance-analytics-dashboard-ju4hpmcv9ah2lpdkmaczlq.streamlit.app/]** *(Note: Replace this with your actual deployed app link once done!)*

---

## ✨ Features
- **Interactive Sidebar Filters:** Multi-select filter to view analysis for specific departments (CSE, EEE, Civil, BBA) dynamically.
- **Key Performance Indicators (KPIs):** Real-time tracking of Total Students, Average CGPA, and Average Study Hours.
- **Data Visualizations:**
  - *Scatter Chart:* Analyzes the correlation between *Study Hours/Day* vs *CGPA*.
  - *Bar Chart:* Compares the *Average CGPA* across different departments.
- **Robust Error Handling:** Features customized clean warnings (`st.warning`) preventing system crashes when no filters are selected.
- **Interactive Data Table:** A fully scrollable and responsive data grid showcasing the entire dataset.

---

## 🛠️ Tech Stack & Concepts Covered
- **Frontend/UI:** Streamlit (Web Framework)
- **Data Manipulation:** Pandas (DataFrames, GroupBy, Filtering, Vectorized operations)
- **Mathematical Simulation:** NumPy (Random seed, Integer/Choice random generation, Clipping, Normal distribution)
- **Best Practices:** Streamlit caching (`@st.cache_data`) for high-performance memory utilization.

---

## 📦 File Structure
```text
├── student_analysis.py   # Main application code
├── requirements.txt      # Dependency libraries for deployment
└── README.md             # Project documentation (This file)
