from django.test import TestCase
from django.urls import reverse

from .models import Book, Category


class CatalogTests(TestCase):
    def setUp(self):
        category = Category.objects.create(name='Fiction')
        self.book = Book.objects.create(
            title='The Test',
            author='A. Reader',
            isbn='123456789',
            category=category,
        )

    def test_catalog_page_lists_book(self):
        response = self.client.get(reverse('book_list'))
        self.assertContains(response, 'The Test')
        self.assertEqual(response.status_code, 200)

    def test_catalog_search_by_author(self):
        response = self.client.get(reverse('book_list'), {'q': 'Reader'})
        self.assertContains(response, 'The Test')
