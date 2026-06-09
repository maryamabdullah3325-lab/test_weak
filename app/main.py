from fastapi import FastAPI

app = FastAPI()
books = []
counter = 0


@app.post("/books")
def create_book(book: dict):
    global counter
    counter += 1
    book["id"] = counter
    books.append(book)
    return book


@app.get("/books/{book_id}")
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return book
    return {"error": "not found"}
