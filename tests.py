import pytest
from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_book_name_added(self):
        collector = BooksCollector()

        collector.add_new_book('Щегол')

        assert 'Щегол' in collector.get_books_genre()

    def test_set_book_genre_existing_book_genre_set(self):
        collector = BooksCollector()

        collector.add_new_book('Нежить')
        collector.set_book_genre('Нежить', 'Ужасы')

        assert collector.get_books_genre() == {'Нежить': 'Ужасы'}

    def test_get_book_genre_existing_book_genre_received(self):
        collector = BooksCollector()

        collector.add_new_book('Смешарики. Большая книга историй')
        collector.set_book_genre('Смешарики. Большая книга историй', 'Мультфильмы')

        assert collector.get_book_genre('Смешарики. Большая книга историй') == 'Мультфильмы'

    def test_get_books_with_specific_genre_same_genre_books_received(self):
        collector = BooksCollector()

        collector.add_new_book('Бойня')
        collector.add_new_book('1984')
        collector.set_book_genre('Бойня', 'Фантастика')
        collector.set_book_genre('1984', 'Фантастика')

        assert collector.get_books_with_specific_genre('Фантастика') == ['Бойня', '1984']

    def test_get_books_genre_current_dictionary_displayed(self):
        collector = BooksCollector()

        collector.add_new_book('Бойня')
        collector.set_book_genre('Бойня', 'Фантастика')

        assert collector.get_books_genre() == {'Бойня': 'Фантастика'}
    
    @pytest.mark.parametrize('genre', ['Ужасы', 'Детективы'])
    def test_get_books_for_children_book_with_age_rating_not_in_list(self, genre):
        collector = BooksCollector()

        collector.add_new_book('Водоворот')
        collector.set_book_genre('Водоворот', genre)

        assert 'Водоворот' not in collector.get_books_for_children()

    def test_add_book_in_favorites_existing_book_added_to_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Мы')
        collector.add_book_in_favorites('Мы')

        assert 'Мы' in collector.get_list_of_favorites_books()
    
    def test_delete_book_from_favorites_book_in_favorites_removed(self):
        collector = BooksCollector()

        collector.add_new_book('Задача трёх тел')
        collector.add_book_in_favorites('Задача трёх тел')
        collector.delete_book_from_favorites('Задача трёх тел')
        
        assert 'Задача трёх тел' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_favorites_books_list_received(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Человек-невидимка')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Человек-невидимка')

        assert collector.get_list_of_favorites_books() == ['Дюна', 'Человек-невидимка']

   