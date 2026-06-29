
from fastapi import FastAPI
app = FastAPI()
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2022,
        "is_available": False
    }
]
@app.get("/books/statistics")
def statistics():
    data = {"available_books":0, "borrowed_books": 0}
    for book in books:
        if book["is_available"]:
            data["available_books"] += 1
        else:
            data["borrowed_books"] += 1

    return {
        "total_books": len(books),
        "available_books": data["available_books"],
        "borrowed_books": data["borrowed_books"],
    }
@app.get("/books/categories")
def get_the_catrgories():
    result = set([the_category["category"] for the_category in books])
    return {
        "Danh sách thể loại sách: ": result
    }
@app.get("/books/latest")
def get_the_latest_book():
    result = [the_book for the_book in books if the_book["year"] == max([book["year"] for book in books])]
    title = "No books available" if not result else "Danh sách có năm lớn nhất"
    return {
        "message": title,
        "data": result    
    }