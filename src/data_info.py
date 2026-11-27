"""Inspect a DataFrame and describe it, without ever changing it.

Every function here only reads from `df`. None of them assign to it,
drop from it or use inplace=True, so the uploaded data stays untouched.
"""

import pandas as pd


def get_summary(df: pd.DataFrame) -> dict:
    """Return the headline numbers: rows, columns, missing cells, duplicate rows."""
    rows, columns = df.shape
    return {
        "rows": rows,
        "columns": columns,
        # isnull().sum() counts per column; the second .sum() adds those up.
        "missing_values": int(df.isnull().sum().sum()),
        # duplicated() marks each row that repeats an earlier row exactly.
        "duplicate_rows": int(df.duplicated().sum()),
    }


def get_column_info(df: pd.DataFrame) -> pd.DataFrame:
    """Return one row per column: name, data type, non-null count, missing count.

    This is a table version of df.info(), which only prints to the terminal
    and can't be displayed in Streamlit.
    """
    return pd.DataFrame(
        {
            "Column": df.columns,
            "Data type": df.dtypes.astype(str).values,
            "Non-null count": df.notnull().sum().values,
            "Missing count": df.isnull().sum().values,
        }
    )


def get_numeric_summary(df: pd.DataFrame) -> pd.DataFrame | None:
    """Return describe() for numeric columns, or None if there are none."""
    numeric = df.select_dtypes(include="number")
    if len(numeric.columns) == 0:
        return None
    return numeric.describe()


def get_categorical_summary(df: pd.DataFrame) -> pd.DataFrame | None:
    """Return describe() for non-numeric columns (text, booleans), or None if there are none."""
    categorical = df.select_dtypes(exclude="number")
    if len(categorical.columns) == 0:
        return None
    return categorical.describe()
