# ============================================
# College Placement Data Analysis Web App
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

sns.set_style("whitegrid")

# --------------------------------------------
# Page Configuration
# --------------------------------------------
st.set_page_config(
    page_title="College Placement Analysis",
    page_icon="🎓",
    layout="wide"
)

# --------------------------------------------
# Title
# --------------------------------------------
st.title("🎓 College Placement Data Analysis")
st.markdown("Interactive analysis of factors affecting student placements")

# --------------------------------------------
# Load Dataset
# --------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("college_student_placement_dataset.csv")

df = load_data()

# --------------------------------------------
# Sidebar Options
# --------------------------------------------
st.sidebar.header("🔍 Options")
show_data = st.sidebar.checkbox("Show Raw Dataset")

# --------------------------------------------
# Show Raw Dataset
# --------------------------------------------
if show_data:
    st.subheader("📄 Raw Dataset")
    st.dataframe(df)

# --------------------------------------------
# KPI Metrics
# --------------------------------------------
st.subheader("📊 Key Metrics")

df_kpi = df.copy()
df_kpi['Placement_Num'] = df_kpi['Placement'].map({'Yes': 1, 'No': 0})

placement_rate = df_kpi['Placement_Num'].mean() * 100
internship_rate = df_kpi[df_kpi['Internship_Experience'] == 'Yes']['Placement_Num'].mean() * 100
avg_cgpa = df_kpi['CGPA'].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Overall Placement Rate", f"{placement_rate:.2f}%")
col2.metric("Placement Rate (Internship)", f"{internship_rate:.2f}%")
col3.metric("Average CGPA", f"{avg_cgpa:.2f}")

# --------------------------------------------
# Visualizations
# --------------------------------------------
st.subheader("📈 Visual Analysis")

# Placement Distribution
st.markdown("### Placement Distribution")
fig1, ax1 = plt.subplots()
sns.countplot(x='Placement', data=df, ax=ax1)
st.pyplot(fig1)

# CGPA vs Placement
st.markdown("### CGPA vs Placement")
fig2, ax2 = plt.subplots()
sns.boxplot(x='Placement', y='CGPA', data=df, ax=ax2)
st.pyplot(fig2)

# Internship Impact
st.markdown("### Internship Impact on Placement")
fig3, ax3 = plt.subplots()
sns.countplot(x='Internship_Experience', hue='Placement', data=df, ax=ax3)
st.pyplot(fig3)

# Communication Skills
st.markdown("### Communication Skills vs Placement")
fig4, ax4 = plt.subplots()
sns.boxplot(x='Placement', y='Communication_Skills', data=df, ax=ax4)
st.pyplot(fig4)

# Projects Completed
st.markdown("### Projects Completed vs Placement")
fig5, ax5 = plt.subplots()
sns.boxplot(x='Placement', y='Projects_Completed', data=df, ax=ax5)
st.pyplot(fig5)

# --------------------------------------------
# Correlation Heatmap (FIXED)
# --------------------------------------------
st.subheader("🔥 Correlation Heatmap")

df_corr = df.copy()
df_corr['Placement'] = df_corr['Placement'].map({'Yes': 1, 'No': 0})
df_corr['Internship_Experience'] = df_corr['Internship_Experience'].map({'Yes': 1, 'No': 0})

numeric_df = df_corr.select_dtypes(include=['number'])

fig6, ax6 = plt.subplots(figsize=(10, 5))
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', ax=ax6)
st.pyplot(fig6)

# --------------------------------------------
# Conclusion
# --------------------------------------------
st.subheader("✅ Conclusion")
st.markdown("""
- Internship experience significantly increases placement chances  
- CGPA alone does not guarantee placement  
- Communication skills and projects strongly impact employability  
- Balanced academic and skill profiles lead to better outcomes  
""")
