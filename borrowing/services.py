from datetime import timedelta

from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone

from books.models import Book
from .models import BorrowRecord


class BorrowingError(Exception):
    """Raised when a borrow or return operation violates business rules."""


def borrow_book_for_user(user, book_pk, loan_days=14):
    """Create a BorrowRecord for `user` and mark the book unavailable."""
    with transaction.atomic():
        book = get_object_or_404(Book.objects.select_for_update(), pk=book_pk)
        if not book.available:
            raise BorrowingError('This book is currently unavailable.')

        already_borrowed = BorrowRecord.objects.filter(
            user=user,
            book=book,
            status=BorrowRecord.Status.BORROWED,
        ).exists()
        if already_borrowed:
            raise BorrowingError('You already have an active loan for this book.')

        record = BorrowRecord.objects.create(
            user=user,
            book=book,
            due_date=timezone.localdate() + timedelta(days=loan_days),
        )
        book.available = False
        book.save(update_fields=('available',))
        return record


def return_borrow_record(user, record_pk):
    """Mark an active BorrowRecord as returned and restore book availability."""
    with transaction.atomic():
        record = get_object_or_404(
            BorrowRecord.objects.select_for_update().select_related('book'),
            pk=record_pk,
            user=user,
            status=BorrowRecord.Status.BORROWED,
        )
        record.status = BorrowRecord.Status.RETURNED
        record.returned_at = timezone.now()
        record.save(update_fields=('status', 'returned_at'))
        record.book.available = True
        record.book.save(update_fields=('available',))
        return record
