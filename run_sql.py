import sqlite3

connection = sqlite3.connect("sales.db")
cursor = connection.cursor()

# 1. ТОП-10 регионов по обороту
print("\nТОП-10 регионов по обороту:")

cursor.execute("""
SELECT
    Регион,
    Оборот_розница,
    Доля_розница
FROM regions
ORDER BY Оборот_розница DESC
LIMIT 10;
""")

for row in cursor.fetchall():
    print(row)


# 2. ТОП-10 регионов по доле малого бизнеса
print("\nТОП-10 регионов по доле малого бизнеса:")

cursor.execute("""
SELECT
    Регион,
    Доля_розница,
    Оборот_розница
FROM regions
ORDER BY Доля_розница DESC
LIMIT 10;
""")

for row in cursor.fetchall():
    print(row)


# 3. Где роль малого бизнеса выше в общепите
print("\nГде доля малого бизнеса в общепите выше, чем в рознице:")

cursor.execute("""
SELECT
    Регион,
    Доля_розница,
    Доля_общепит,
    Доля_общепит - Доля_розница AS Разница
FROM regions
WHERE Доля_общепит > Доля_розница
ORDER BY Разница DESC
LIMIT 10;
""")

for row in cursor.fetchall():
    print(row)


# 4. Высокий оборот + высокая доля малого бизнеса
print("\nРегионы с высоким оборотом и высокой долей малого бизнеса:")

cursor.execute("""
SELECT
    Регион,
    Оборот_розница,
    Доля_розница
FROM regions
WHERE Оборот_розница > 150000
  AND Доля_розница > 20
ORDER BY Доля_розница DESC;
""")

for row in cursor.fetchall():
    print(row)


connection.close()