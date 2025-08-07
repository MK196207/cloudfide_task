import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    # Sprawdzenie poprawności nazw kolumn
    if not (all(re.fullmatch(r'^[a-zA-Z_]+$', col) for col in df.columns) and
            re.fullmatch(r'^[a-zA-Z_]+$', new_column)):
        return pd.DataFrame()

    # Usunięcie spacji
    role_clean = role.replace(" ", "")

    # Sprawdzenie formuły i wyciągnięcie kolumn i operatora
    if not re.fullmatch(r'^[a-zA-Z_]+[\+\-\*][a-zA-Z_]+$', role_clean):
        return pd.DataFrame()

    operator = re.search(r'[\+\-\*]', role_clean).group()
    col1, col2 = re.split(r'[\+\-\*]', role_clean)

    # Sprawdzenie czy kolumny istnieją
    if col1 not in df.columns or col2 not in df.columns:
        return pd.DataFrame()

    # Obliczenie nowej kolumny
    try:
        if operator == '+':
            df[new_column] = df[col1] + df[col2]
        elif operator == '-':
            df[new_column] = df[col1] - df[col2]
        elif operator == '*':
            df[new_column] = df[col1] * df[col2]
    except:
        return pd.DataFrame()

    return df