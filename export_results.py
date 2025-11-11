from mongo_connect import get_db
import pandas as pd

db, movies_col = get_db()

def export_partial_data():
    """Export selected fields to a CSV file."""
    cursor = movies_col.find({}, {"_id": 1, "title": 1, "year": 1, "rating": 1, "Director": 1})
    df = pd.DataFrame(list(cursor))
    df.to_csv("partial_data.csv", index=False)
    print("Exported selected fields to partial_data.csv successfully!")
