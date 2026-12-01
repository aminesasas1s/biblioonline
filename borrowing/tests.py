from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from books.models import Book
from .models import BorrowRecord


class BorrowingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='reader', password='StrongPass123!')
        self.book = Book.objects.create(title='Borrow Me', author='Author', isbn='987654321')

    def test_authenticated_user_can_borrow_available_book(self):
        self.client.login(username='reader', password='StrongPass123!')
        response = self.client.post(reverse('borrow_book', args=[self.book.pk]))
        self.assertRedirects(response, reverse('book_detail', args=[self.book.pk]))
        self.book.refresh_from_db()
        self.assertFalse(self.book.available)
        self.assertTrue(BorrowRecord.objects.filter(user=self.user, book=self.book).exists())

    def test_borrowing_requires_authentication(self):
        response = self.client.post(reverse('borrow_book', args=[self.book.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.url.startswith(reverse('login')))
