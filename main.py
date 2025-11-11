import json
from mongo_connect import get_db
from movie_operations import add_movie, get_movie_by_title, update_movie_rating, delete_movie
from movie_operations import year_with_most_movies, average_votes_per_year, movies_after_1999
from export_results import export_partial_data

# ------------------- Step 1: Connect to MongoDB -------------------
db, movies_col = get_db()

# ------------------- Step 2: Load JSON dataset -------------------
with open("movies.json", "r", encoding="utf-8") as f:
    movies_list = json.load(f)

# ------------------- Step 2a: Optional Cleaning -------------------
# Remove movies with missing critical fields
required_keys = ["title", "year", "rating", "Director", "Votes"]

cleaned_movies = [
    movie for movie in movies_list
    if all(key in movie and movie[key] not in [None, ""] for key in required_keys)
]

# ------------------- Step 3: Insert into MongoDB -------------------
if cleaned_movies:
    if movies_col.count_documents({}) == 0:
        result = movies_col.insert_many(cleaned_movies)
        print(f"{len(result.inserted_ids)} movie records inserted successfully!")
    else:
        print("Movies collection already has data, skipping bulk insert.")
else:
    print("No valid movies found to insert!")

# ------------------- Step 4: CRUD Operations -------------------
example_movie = {
    "title": "New World",
    "year": 2022,
    "rating": "PG-13",
    "Director": "Ogbu Henry",
    "Votes": 5500
}

add_movie(example_movie)
get_movie_by_title("New World")
update_movie_rating("New World", "R")
movies_after_1999()
year_with_most_movies()
average_votes_per_year(2007)
delete_movie("New World")

# ------------------- Step 5: Export selected fields -------------------
export_partial_data()
