import pandas as pd

df = pd.read_csv("richest_people_2026.csv")
# 1. Extract only the first name of each political leader into a column named leader_first_name.
# df["leader_first_name"] = df["political_leader"].str.extract(r"^(\w+)")
# print(df[["political_leader", "leader_first_name"]])


# 2. Extract the four-digit year from political_leader into power_start_year. Preserve missing values safely.
# df["power_start_year"] = pd.to_numeric(
#     df["political_leader"].str.extract(r"(\d{4})")[0],
#     errors="coerce"
# )
# print(df[["political_leader", "power_start_year"]])

# 3. Calculate years_in_power using 2026.
# df["years_in_power"] = 2026 - df["power_start_year"]
# print(df[["political_leader", "years_in_power"]])

# 4. Create leader_experience with Beginner (under 5 years), Intermediate (5–10 years), and Experienced (above 10 years). Handle missing values.
# def experience(years):
#     if pd.isna(years):
#         return "Unknown"
#     elif years < 5:
#         return "Beginner"
#     elif years <= 10:
#         return "Intermediate"
#     else:
#         return "Experienced"

# df["leader_experience"] = df["years_in_power"].apply(experience)

# print(df[["years_in_power", "leader_experience"]])


# 5. Display all billionaire records where country_long is India.
# india_records = df[df["country_long"] == "India"]

# print(india_records)

# # 6. Count billionaire records in each continent.
# continent_count = df["continent"].value_counts()

# print(continent_count)

# # 7. Find the top 5 countries by billionaire record count.
# top_5_countries = df["country_long"].value_counts().head(5)

# print(top_5_countries)

# 8. Create is_top_10_military with 1 for military rank 1–10 and 0 otherwise. Decide how you will treat missing ranks.
# df["is_top_10_military"] = (
#     df["military_power"].between(1, 10)
# ).fillna(False).astype(int)

# print(df[["military_power", "is_top_10_military"]])

# 9. Find leaders whose current tenure started after 2020.
# leaders_after_2020 = df[df["power_start_year"] > 2020]

# print(leaders_after_2020[["political_leader", "power_start_year"]])

# # 10. Find the continent with the lowest average military rank.
# average_rank = df.groupby("continent")["military_power"].mean()

# print(average_rank)

# print("\nContinent with lowest average military rank:")
# print(average_rank.idxmin())

# 11. Create city_country by joining city and country_long with a comma and space.
# df["city_country"] = (
#     df["city"].fillna("") + ", " + df["country_long"].fillna("")
# )

# print(df[["city", "country_long", "city_country"]])

# 12. Count the number of unique political leader names.
# unique_leaders = df["political_leader"].nunique()

# print("Number of unique political leaders:", unique_leaders)

# # 13. Display all records where currency is USD, ignoring case differences.
# usd_records = df[
#     df["currency"].str.upper() == "USD"
# ]

# print(usd_records)

# 14. Create leader_tenure_group with Short (under 5), Medium (5–10), Long (above 10), and Unknown for missing.
# def tenure_group(years):
#     if pd.isna(years):
#         return "Unknown"
#     elif years < 5:
#         return "Short"
#     elif years <= 10:
#         return "Medium"
#     else:
#         return "Long"

# df["leader_tenure_group"] = df["years_in_power"].apply(tenure_group)

# print(df[["years_in_power", "leader_tenure_group"]])

# 15. Export the final engineered dataset to a new CSV file without the DataFrame index.
# df.to_csv("richest_people_2026_engineered.csv", index=False)

# print("Dataset exported successfully!")
