"""Load uploaded CSV and Excel files into pandas DataFrames.

This module knows nothing about Streamlit's UI. It receives a file object,
returns a DataFrame, or raises FileLoadError with a message a user can read.
"""

from pathlib import Path

import pandas as pd

SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


class FileLoadError(Exception):
    """Raised when an uploaded file can't be turned into a DataFrame."""


def load_file(uploaded_file) -> pd.DataFrame:
    """Read an uploaded CSV or Excel file and return it as a DataFrame.

    Raises FileLoadError if the file type is unsupported, the file is empty,
    or pandas can't read it.
    """
    extension = Path(uploaded_file.name).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise FileLoadError(
            f"Unsupported file type '{extension}'. Please upload a .csv, .xlsx or .xls file."
        )

    if uploaded_file.size == 0:
        raise FileLoadError("The file is empty (0 bytes).")

    # Streamlit reruns the script on every interaction. Rewinding to the start
    # guarantees pandas reads the whole file, even if something read it before.
    uploaded_file.seek(0)

    try:
        if extension == ".csv":
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except pd.errors.EmptyDataError as error:
        raise FileLoadError("The file has no columns or data to read.") from error
    except pd.errors.ParserError as error:
        raise FileLoadError(
            "The CSV file is malformed (for example, rows have different numbers of columns)."
        ) from error
    except UnicodeDecodeError as error:
        raise FileLoadError(
            "The file's text encoding isn't UTF-8. Re-save it as 'CSV UTF-8' and try again."
        ) from error
    except Exception as error:
        # Corrupted Excel files fail in many ways (BadZipFile, XLRDError,
        # ValueError...). We catch them all here so the app never crashes.
        raise FileLoadError(f"The file couldn't be read. It may be corrupted. Details: {error}") from error

    if df.empty:
        raise FileLoadError("The file has column headers but no data rows.")

    return df
