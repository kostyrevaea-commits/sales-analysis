import pandas as pd
import matplotlib.pyplot as plt


file_path = "Pril_Torgov_2025.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Т.2.4",
    header=None
)

print("Размер таблицы:", df.shape)

df = df.iloc[6:].copy()

df.columns = [
    "Регион",
    "Оборот_розница",
    "Доля_розница",
    "Оборот_общепит",
    "Доля_общепит"
]

df = df.dropna(subset=["Регион"])

df_regions = df[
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
    df_regions[column] = pd.to_numeric(
        df_regions[column],
        errors="coerce"
    )

print("\nОчищенная таблица:")
print(
    df_regions.head(10).to_string(index=False)
)


top_turnover = df_regions.sort_values(
    "Оборот_розница",
    ascending=False
).head(10)

print("\nТОП-10 регионов по обороту розничной торговли:")
print(
    top_turnover[
        ["Регион", "Оборот_розница", "Доля_розница"]
    ].to_string(index=False)
)


top_share = df_regions.sort_values(
    "Доля_розница",
    ascending=False
).head(10)

print("\nТОП-10 регионов по доле малого бизнеса в розничной торговле:")
print(
    top_share[
        ["Регион", "Доля_розница", "Оборот_розница"]
    ].to_string(index=False)
)


top_food = df_regions.sort_values(
    "Доля_общепит",
    ascending=False
).head(10)

print("\nТОП-10 регионов по доле малого бизнеса в общественном питании:")
print(
    top_food[
        ["Регион", "Доля_общепит", "Оборот_общепит"]
    ].to_string(index=False)
)

df_regions["Разница_долей"] = (
    df_regions["Доля_общепит"]
    - df_regions["Доля_розница"]
)

top_difference = df_regions.sort_values(
    "Разница_долей",
    ascending=False
).head(10)

print(
    "\nТОП-10 регионов, где роль малого бизнеса "
    "в общепите выше, чем в рознице:"
)

print(
    top_difference[
        [
            "Регион",
            "Доля_розница",
            "Доля_общепит",
            "Разница_долей"
        ]
    ].to_string(index=False)
)

df_regions["Ранг_оборота"] = df_regions[
    "Оборот_розница"
].rank(
    ascending=False
)

df_regions["Ранг_доли"] = df_regions[
    "Доля_розница"
].rank(
    ascending=False
)

df_regions["Итоговый_рейтинг"] = (
    df_regions["Ранг_оборота"]
    + df_regions["Ранг_доли"]
)

top_business_regions = df_regions.sort_values(
    "Итоговый_рейтинг"
).head(10)

print(
    "\nТОП-10 регионов по сочетанию "
    "оборота и роли малого бизнеса:"
)

print(
    top_business_regions[
        [
            "Регион",
            "Оборот_розница",
            "Доля_розница",
            "Итоговый_рейтинг"
        ]
    ].to_string(index=False)
)


plt.figure(figsize=(12, 6))

plt.bar(
    top_turnover["Регион"],
    top_turnover["Оборот_розница"]
)

plt.xticks(rotation=45, ha="right")
plt.title(
    "ТОП-10 регионов по обороту розничной торговли"
)
plt.ylabel("Оборот, млн руб.")

plt.tight_layout()

plt.savefig(
    "top_turnover.png",
    dpi=300
)

plt.show()


plt.figure(figsize=(12, 6))

plt.bar(
    top_share["Регион"],
    top_share["Доля_розница"]
)

plt.xticks(rotation=45, ha="right")
plt.title(
    "ТОП-10 регионов по доле малого бизнеса в рознице"
)
plt.ylabel("Доля малого бизнеса, %")

plt.tight_layout()

plt.savefig(
    "top_small_business_share.png",
    dpi=300
)

plt.show()


plt.figure(figsize=(10, 6))

plt.scatter(
    df_regions["Оборот_розница"],
    df_regions["Доля_розница"]
)

plt.xlabel(
    "Оборот розничной торговли, млн руб."
)

plt.ylabel(
    "Доля малого бизнеса, %"
)

plt.title(
    "Оборот розничной торговли и роль малого бизнеса"
)

plt.grid(
    True,
    alpha=0.3
)


interesting_regions = [
    "г. Москва",
    "Чеченская Республика",
    "Приморский край",
    "Новосибирская область",
    "Республика Татарстан",
    "Ростовская область"
]

for _, row in df_regions[
    df_regions["Регион"].isin(interesting_regions)
].iterrows():

    plt.annotate(
        row["Регион"],
        (
            row["Оборот_розница"],
            row["Доля_розница"]
        ),
        xytext=(5, 5),
        textcoords="offset points"
    )

plt.tight_layout()

plt.savefig(
    "turnover_vs_small_business.png",
    dpi=300
)

plt.show()


print("\nАнализ завершён.")
