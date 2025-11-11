from mongo_connect import get_db
from pymongo import UpdateOne

db, movies_col = get_db()

# --------------------- CRUD Operations ---------------------

def add_movie(movie):
    """Add a new movie to the collection."""
    result = movies_col.insert_one(movie)
    print(f"Movie added with ID: {result.inserted_id}")

def get_movie_by_title(title):
    """Retrieve a movie by its title."""
    movie = movies_col.find_one({"title": title})
    if movie:
        print(f"Found Movie: {movie}")
    else:
        print(f"No movie found with title '{title}'")

def update_movie_rating(title, new_rating):
    """Update the rating of a movie."""
    result = movies_col.update_one(
        {"title": title},
        {"$set": {"rating": new_rating}}
    )
    if result.modified_count > 0:
        print(f"Updated '{title}' rating to {new_rating}.")
    else:
        print(f"No updates made. Movie '{title}' may not exist.")

def delete_movie(title):
    """Delete a movie by its title."""
    result = movies_col.delete_one({"title": title})
    if result.deleted_count > 0:
        print(f"Deleted movie '{title}'.")
    else:
        print(f"No movie found with title '{title}'.")

# --------------------- Aggregation / Analytics ---------------------

def year_with_most_movies():
    pipeline = [
        {"$group": {"_id": "$year", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 1}
    ]
    result = list(movies_col.aggregate(pipeline))
    print(f"Year with Most Movies: {result}")
    return result

def average_votes_per_year(year):
    pipeline = [
        {"$match": {"year": year}},
        {"$group": {"_id": "$year", "avg_votes": {"$avg": "$Votes"}}}
    ]
    result = list(movies_col.aggregate(pipeline))
    print(f"Average Votes in {year}: {result}")
    return result

def movies_after_1999():
    count = movies_col.count_documents({"year": {"$gt": 1999}})
    print(f"Movies released after 1999: {count}")
    return count
