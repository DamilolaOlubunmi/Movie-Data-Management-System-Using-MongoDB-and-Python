from pymongo import MongoClient

def get_db():
    """
    Connect to MongoDB and return the database and collection.
    """
    # Replace the URI with your MongoDB Atlas URI if needed
    client = MongoClient("mongodb://localhost:27017/")  
    db = client["entertainment"]       # database name
    collection = db["movies"]          # collection name

    print("Connected to MongoDB successfully!")
    return db, collection
