Тесты для тестирования BooksCollectors

1. test_add_new_book_book_name_length_book_added 
проверка добавления новой книги в список книг, согласно ГЗ длины названия книги 
в тесте использована параметризация
2. test_set_book_genre_existing_book_genre_set
проверка установки жанра для добавленной книги
3. test_get_book_genre_existing_book_genre_received
проверка получения жанра книги по ее названию
4. test_get_books_with_specific_genre_same_genre_books_received
проверка получения списка книг с выбранным жанром
5. test_get_books_genre_current_dictionary_displayed
проверка получения текущего словаря книг и их жанров
6. test_get_books_for_children_book_with_age_rating_not_in_list
проверка, что книги с указанными в genre_age_rating жанрами не попадают в список книг для детей
в тесте использована параметризация
7. test_add_book_in_favorites_existing_book_added_to_favorites
проверка добавления книги в избранное
8. test_delete_book_from_favorites_book_in_favorites_removed
проверка удаления книги из избранного
9. test_get_list_of_favorites_books_favorites_books_list_received
проверка получения списка избранных книг