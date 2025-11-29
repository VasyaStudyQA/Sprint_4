from main import BooksCollector
import pytest


@pytest.fixture()
def collector():
    return BooksCollector()

@pytest.fixture()
def collector_book_no_genre():
    collector = BooksCollector()
    collector.books_genre["Кладбище домашних животных"] = ""
    return collector

@pytest.fixture
def collector_books_with_genre():
    collector = BooksCollector()
    collector.books_genre = {
        "Кладбище домашних животных": "Ужасы",
        "Я, робот": "Фантастика",
        "Нимформация": "Фантастика",
        "Записки о Шерлоке Холмсе": "Детективы",
        "Жанр книги - мультфильм, серьезно?": "Мультфильмы",
        "Двенадцать стульев": "Комедии"
    }
    return collector

@pytest.fixture
def collector_with_favorites():
    collector = BooksCollector()
    collector.favorites = [
        "Жанр книги - мультфильм, серьезно?",
        "Записки о Шерлоке Холмсе",
        "Я, робот"
    ]
    return collector