import pytest
from main import BooksCollector


@pytest.fixture
def collector(): # Создание экземпляра (Instantiation)
    collector = BooksCollector()
    return collector