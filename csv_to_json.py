import pandas as pd
import json

# Replace with your CSV path
csv_file = "movies.csv"
df = pd.read_csv(csv_file)

print("Original columns:", df.columns)  # see all columns

# Drop rows where 'title_year' or 'director_name' is missing
df = df.dropna(subset=['movie_title', 'title_year', 'director_name', 'imdb_score', 'num_voted_users'])


# Select only needed columns
needed_columns = ["movie_title", "title_year", "imdb_score", "director_name", "num_voted_users"]
df_selected = df[needed_columns]

# Rename columns to your preferred names
df_selected = df_selected.rename(columns={
    "movie_title": "title",
    "title_year": "year",
    "imdb_score": "rating",
    "director_name": "Director",
    "num_voted_users": "Votes"
})

print(df_selected.head())  # check first 5 rows

# Save CSV with new column names
df_selected.to_csv("movies_selected.csv", index=False)
print("Saved selected columns to movies_selected.csv")

# Convert to JSON
movies_list = df_selected.to_dict(orient="records")
with open("movies.json", "w", encoding="utf-8") as f:
    json.dump(movies_list, f, indent=4, ensure_ascii=False)

print("Saved selected columns to movies.json")
