import streamlit as st

from src.data_info import (
    get_categorical_summary,
    get_column_info,
    get_numeric_summary,
    get_summary,
)
from src.data_loader import FileLoadError, load_file

st.title("Data Analyzer")
st.write("Upload a CSV or Excel file to preview, clean and analyze your data.")

# ---------- Upload ----------
uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx", "xls"])

if uploaded_file is None:
    st.info("Waiting for a file. Supported formats: .csv, .xlsx, .xls")
    st.stop()

try:
    df = load_file(uploaded_file)
except FileLoadError as error:
    st.error(str(error))
    st.stop()

if df.empty:
    st.warning("The dataset has no rows to inspect.")
    st.stop()

st.success(f"Loaded **{uploaded_file.name}**")

# ---------- 1. Dataset summary ----------
st.header("Dataset summary")
summary = get_summary(df)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Rows", f"{summary['rows']:,}")
col2.metric("Columns", summary["columns"])
col3.metric("Missing values", f"{summary['missing_values']:,}")
col4.metric("Duplicate rows", f"{summary['duplicate_rows']:,}")

# ---------- 2. Data preview ----------
st.header("Data preview")
preview_rows = st.selectbox("Rows to preview", [5, 10, 20, 50])
st.dataframe(df.head(preview_rows))

# ---------- 3. Column information ----------
st.header("Column information")
st.dataframe(get_column_info(df), hide_index=True)

# ---------- 4. Statistical summary ----------
st.header("Statistical summary")

st.subheader("Numeric columns")
numeric_summary = get_numeric_summary(df)
if numeric_summary is None:
    st.info("This dataset has no numeric columns.")
else:
    st.dataframe(numeric_summary)

st.subheader("Text and other columns")
categorical_summary = get_categorical_summary(df)
if categorical_summary is None:
    st.info("This dataset has no text or other non-numeric columns.")
else:
    st.dataframe(categorical_summary)
