import pandas as pd
import sqlite3

# Загружаем Excel
df = pd.read_excel(
    "Pril_Torgov_2025.xlsx",
    sheet_name="Т.2.4",
    header=None
)

# Убираем служебные строки
df = df.iloc[6:].copy()

# Названия столбцов
df.columns = [
    "Регион",
    "Оборот_розница",
    "Доля_розница",
    "Оборот_общепит",
    "Доля_общепит"
]

# Убираем пустые строки
df = df.dropna(subset=["Регион"])

# Убираем Россию и федеральные округа
df = df[
    ~df["Регион"].str.contains(
        "Российская Федерация|федеральный округ",
        case=False,
        na=False
    )
].copy()

# Преобразуем числа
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

# Создаём SQLite-базу
connection = sqlite3.connect("sales.db")

# Записываем таблицу в базу
df.to_sql(
    "regions",
    connection,
    if_exists="replace",
    index=False
)

connection.close()

print("База данных создана!")
print("Количество регионов:", len(df))