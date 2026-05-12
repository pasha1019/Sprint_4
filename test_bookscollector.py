import pytest
from main import BooksCollector


class TestBooksCollector:
    @pytest.fixture
    def collector(self): # Создание экземпляра (Instantiation)
        return BooksCollector()

    @pytest.mark.parametrize('book', ['Z', 'Неуловимые Мстители Корона Российской им', 'The Great Gatsby'])
    def test_add_new_book_add_correct_name_book(self,collector, book):
        collector.add_new_book(book)
        assert collector.get_book_genre(book) == ''


    @pytest.mark.parametrize('book', ['', 'fFzAbrdHRDMxTzGAmDCurUaATIwqgylCMORwdhiKz'])
    def test_add_new_book_add_incorrect_name_book(self, collector, book):
        book = book
        collector.add_new_book(book)
        assert collector.get_book_genre(book) is None and len(collector.books_genre) == 0


    @pytest.mark.parametrize('book,genre', [
        ['Star Wars', 'Фантастика'],
        ['Оно', 'Ужасы'],
        ['True Detective', 'Детективы'],
        ['Король Лев', 'Мультфильмы'],
        ['Час пик', 'Комедии']
    ])
    def test_set_book_genre_value_in_genre(self, collector, book, genre):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        assert collector.get_book_genre(book) == genre


    def test_set_book_genre_value_not_in_genre(self, collector):
        book = 'Star Wars'
        collector.add_new_book(book)
        collector.set_book_genre(book, 'Фэнтези')
        assert collector.get_book_genre(book) == ''


    @pytest.mark.parametrize('book,genre', [
        ['Star Wars', 'Фантастика'],
        ['Оно', 'Ужасы'],
        ['True Detective', 'Детективы'],
        ['Король Лев', 'Мультфильмы'],
        ['Час пик', 'Комедии']
    ])
    def test_get_book_genre_correct_value(self, collector, book, genre):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        assert collector.get_book_genre(book) == genre


    def test_get_book_genre_incorrect_value(self, collector):
        book = 'Star Wars'
        collector.add_new_book(book)
        collector.set_book_genre(book, 'Фантастика')
        book = 'Stars Wars'
        assert collector.get_book_genre(book) is None

    def test_get_books_with_specific_genre_correct_value(self, collector):
        book1 = ['Star Wars', 'Фантастика']
        book2 = ['Король Лев', 'Мультфильмы']
        for book in (book1, book2): # add 2 books
            collector.add_new_book(str(book[0]))
            collector.set_book_genre(str(book[0]), str(book[1]))
        assert collector.get_books_with_specific_genre(book1[1]) == [book1[0]]

    @pytest.mark.parametrize('book,genre', [
        ['Star Wars', 'Фантастика'],
        ['Оно', 'Ужасы'],
        ['True Detective', 'Детективы'],
        ['Король Лев', 'Мультфильмы'],
        ['Час пик', 'Комедии']
    ])
    def test_get_books_genre_return_correct_list(self, collector, book, genre):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        result = collector.get_books_genre()
        assert book in result and result[book] == genre

    @pytest.mark.parametrize('book,genre', [
        ['Star Wars', 'Фантастика'],
        ['Король Лев', 'Мультфильмы'],
        ['Час пик', 'Комедии']
    ])
    def test_get_books_for_children_age_rating_less_18(self, collector, book, genre):
        collector.add_new_book(book)
        collector.set_book_genre(book, genre)
        assert len(collector.get_books_for_children()) == 1


    @pytest.mark.parametrize('book', ['Star Wars', 'Оно'])
    def test_add_book_in_favorites_correct_value(self, collector, book):
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        assert book in collector.favorites


    def test_delete_book_from_favorites_book_correct_name(self, collector):
        book = 'Кошмар на улице вязов'
        collector.add_new_book(book)
        collector.add_book_in_favorites(book)
        collector.delete_book_from_favorites(book)
        assert book not in collector.favorites


    def test_get_list_of_favorites_books_five_values(self, collector):
        books = [
            ['Star Wars', 'Фантастика'],
            ['Оно', 'Ужасы'],
            ['True Detective', 'Детективы'],
            ['Король Лев', 'Мультфильмы'],
            ['Час пик', 'Комедии']
        ]
        for book in books:
            collector.add_new_book(book[0])
            collector.add_book_in_favorites(book[0])
            assert book[0] in collector.favorites
        assert len(collector.get_list_of_favorites_books()) == 5
