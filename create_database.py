import pandas as pd
import sqlite3

df = pd.read_excel(
    "Pril_Torgov_2025.xlsx",
    sheet_name="Т.2.4",
    header=None
)

df = df.iloc[6:].copy()

df.columns = [
    "Регион",
    "Оборот_розница",
    "Доля_розница",
    "Оборот_общепит",
    "Доля_общепит"
]

df = df.dropna(subset=["Регион"])

df = df[
    ~df["Регион"].str.contains(
        "Российская Федерация|федеральный округ",
        case=False,
        na=False
    )
].copy()

numeric_columns = [
    "Оборот_розница",
    "Доля_розница",
    "Оборот_общепит",
    "Доля_общепит"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

connection = sqlite3.connect("sales.db")

df.to_sql(
    "regions",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("База данных создана!")
print("Количество регионов:", len(df))
