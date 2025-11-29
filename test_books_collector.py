import pytest


class TestBooksCollector:

    def test_add_new_book_book_added(self, collector):
        collector.add_new_book("Кладбище домашних животных")
        assert "Кладбище домашних животных" in collector.books_genre and \
        collector.books_genre["Кладбище домашних животных"] == ""

    def test_set_book_genre_genre_setted(self, collector_book_no_genre):
        collector_book_no_genre.set_book_genre('Кладбище домашних животных', 'Ужасы')
        assert collector_book_no_genre.books_genre['Кладбище домашних животных'] == 'Ужасы'

    def test_get_book_genre_genre_geted(self, collector_books_with_genre):
        assert collector_books_with_genre.get_book_genre('Кладбище домашних животных') == 'Ужасы'

    def test_get_books_with_specific_genre_books_geted(self, collector_books_with_genre):
        assert collector_books_with_genre.get_books_with_specific_genre('Фантастика') == ["Я, робот", "Нимформация"]

    def test_get_books_genre_genres_geted(self, collector_books_with_genre):
        assert collector_books_with_genre.get_books_genre() == collector_books_with_genre.books_genre

    def test_get_books_for_children_children_books(self, collector_books_with_genre):
        assert collector_books_with_genre.get_books_for_children() == ["Я, робот", "Нимформация", "Жанр книги - мультфильм, серьезно?", "Двенадцать стульев"]

    def test_add_book_in_favorites_book_added(self, collector_books_with_genre):
        collector_books_with_genre.add_book_in_favorites('Я, робот')
        assert 'Я, робот' in collector_books_with_genre.favorites

    @pytest.mark.parametrize(
        'book',
        ["Жанр книги - мультфильм, серьезно?",
        "Записки о Шерлоке Холмсе"]
    )
    def test_delete_book_from_favorites_books_books_deleted(self, book, collector_with_favorites):
        collector_with_favorites.delete_book_from_favorites(book)
        assert book not in collector_with_favorites.favorites

    def test_get_list_of_favorites_books_list_geted(self, collector_with_favorites):
        assert collector_with_favorites.get_list_of_favorites_books() == ["Жанр книги - мультфильм, серьезно?", "Записки о Шерлоке Холмсе", "Я, робот"]