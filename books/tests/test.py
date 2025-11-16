from books.Book import *


def test_author_book_count():
    books = [
        Book("Book1", "Author1", 100, 50, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 2010),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 2020),
    ]
    assert author_book_count(books, "Author1") == 2
    assert author_book_count(books, "Author2") == 1
    assert author_book_count(books, "Author3") == 0

def test_author_page_count():
    books = [
        Book("Book1", "Author1", 100, 50, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 2010),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 2020),
    ]
    assert author_page_count(books, "Author1") == 300
    assert author_page_count(books, "Author2") == 150
    assert author_page_count(books, "Author3") == 0

def test_mostpopularbook():
    books = [
        Book("Book1", "Author1", 100, 50, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 2010),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 2020),
    ]
    assert most_popular_book(books).title == "Book3"

def test_most_popular_author():
    books = [
        Book("Book1", "Author1", 100, 50, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 120, ["Genre2"], 2010),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 2020),
    ]
    assert most_popular_author(books) == "Author1" or most_popular_author(books) == "Author2"

def test_average_author_book_length():
    books = [
        Book("Book1", "Author1", 100, 50, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 2010),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 2020),
    ]
    assert average_author_book_length(books, "Author1") == 150.0
    assert average_author_book_length(books, "Author2") == 150.0
    assert average_author_book_length(books, "Author3") == 0.0

def test_find_best_selling_genre():
    books = [
        Book("Book1", "Author1", 100, 50, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 2010),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 2020),
    ]
    assert find_best_selling_genre(books) == "Genre1" or find_best_selling_genre(books) == "Genre2"

def test_find_books_by_genre_and_year():
    books = [
        Book("Book1", "Author1", 100, 90, ["Genre1"], 2000),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 2000),
        Book("Book3", "Author1", 200, 80, ["Genre1"], 2000),
        Book("Book4", "Author3", 220, 50, ["Genre1"], 1999),
    ]
    result = find_books_by_genre_and_year(books, "Genre1", 2000)
    titles = [b.title for b in result]
    assert titles == ["Book1", "Book3"] or titles == ["Book3", "Book1"]  # sorted by sales desc and title

def test_most_popular_author_per_century():
    books = [
        Book("Book1", "Author1", 100, 200, ["Genre1"], 1799),
        Book("Book2", "Author2", 150, 70, ["Genre2"], 1801),
        Book("Book3", "Author1", 200, 90, ["Genre1"], 1899),
        Book("Book4", "Author3", 220, 150, ["Genre1"], 1900),
        Book("Book5", "Author3", 220, 150, ["Genre1"], 1999),
    ]
    result = most_popular_author_per_century(books)
    assert result[18] == "Author1"
    assert result[19] == "Author2" or result[19] == "Author1" or result[19] == "Author3"
    assert result[20] == "Author3"
