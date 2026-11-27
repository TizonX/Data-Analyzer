import streamlit as st

from src.data_loader import FileLoadError, load_file

st.title("Data Analyzer")
st.write("Upload a CSV or Excel file to preview, clean and analyze your data.")

uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx", "xls"])

if uploaded_file is None:
    st.info("Waiting for a file. Supported formats: .csv, .xlsx, .xls")
    st.stop()

try:
    df = load_file(uploaded_file)
except FileLoadError as error:
    st.error(str(error))
    st.stop()

st.success("File loaded successfully.")
st.write(f"**File:** {uploaded_file.name}  |  **Rows:** {len(df):,}  |  **Columns:** {len(df.columns)}")

st.subheader("First five rows")
st.dataframe(df.head())
