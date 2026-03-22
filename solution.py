import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    # extract column names, operator
    match = re.fullmatch(r"\s*([A-Za-z_]+)\s*([+\-*/])\s*([A-Za-z_]+)\s*", role)
    if not match:
        return pd.DataFrame()
    col1, op, col2 = match.groups()

    # validate columns
    if not {col1, col2}.issubset(df.columns):
        return pd.DataFrame()

    # validate new_column
    new_column = new_column.strip()
    if not re.fullmatch(r"[A-Za-z_]+", new_column):
        return pd.DataFrame()

    # create new df with new_column
    df = df.copy()

    if op == "+":
        df[new_column] = df[col1] + df[col2]
    elif op == "-":
        df[new_column] = df[col1] - df[col2]
    elif op == "*":
        df[new_column] = df[col1] * df[col2]
    elif op == "/":
        df[new_column] = df[col1] / df[col2]

    return df