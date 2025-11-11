# Movie Data Management System Using MongoDB and Python

## Description
A Python-based system to manage and analyze movie data using MongoDB.  
This project allows you to import movie data, perform CRUD operations, run analytics queries, and export selected data to CSV.

---

## Features
- Connect to MongoDB (local or Atlas) using PyMongo
- Import movie data from JSON
- Perform CRUD operations (Create, Read, Update, Delete)
- Run aggregation and analytics queries:
  - Year with most movies
  - Average votes per year
  - Count of movies released after a given year
- Export selected fields to CSV using Pandas

---

## Technologies
- Python 3.8+
- MongoDB
- PyMongo
- Pandas
- JSON

---

## Project Structure
mongodb_python_project/
│\
├── csv_to_json.py  # Conversion of my csv file to json file plus data cleaning code\
├── mongo_connect.py  # MongoDB connection code \
├── movie_operations.py  # CRUD and analytics functions\
├── export_results.py  # Export logic to CSV\
├── main.py  # Main script to run all tasks\
├── movies.json  # Movie dataset\
├── log_screenshot.png  # A screenshot of my run result \
├── movies.csv  # Movie dataset in csv before conversion and cleaning \
└── partial_data.csv  # Exported CSV data



## Installation
1. Clone the repository:
```bash
git clone <repository-url>
```
2. Install dependencies:

```bash
pip install pymongo pandas
```
Ensure MongoDB is running (local or Atlas).

## Usage
1. Place your movies.json dataset in the project folder.

2. Run the main script:

```bash
python main.py
```
3. The script will:

- Insert movies into MongoDB

- Perform CRUD operations

- Run analytics queries

- Export selected fields to partial_data.csv

## Notes

- Make sure the JSON dataset has the following keys:
title, year, rating, Director, Votes

- The system will skip inserting movies if the collection already has data.