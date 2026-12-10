import requests
import sqlite3
url = "https://openlibrary.org/search.json?q=python&limit=10"
response = requests.get(url, timeout=15)
response.raise_for_status()
data = response.json()
connection = sqlite3.connect("books.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,
    publication_year INTEGER
)
""")
for book in data["docs"]:
    title = book.get("title")
    authors = book.get("author_name", [])
    author = authors[0] if authors else "Unknown"
    year = book.get("first_publish_year")
    if title:
        cursor.execute("""
        INSERT INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
        """, (title, author, year))
connection.commit()
cursor.execute("""
SELECT title, author, publication_year
FROM books
""")
records = cursor.fetchall()
for record in records:
    print(record)
connection.close()