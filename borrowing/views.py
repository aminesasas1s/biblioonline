from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from books.models import Book
from .models import BorrowRecord


@login_required
@require_POST
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    with transaction.atomic():
        book = Book.objects.select_for_update().get(pk=book.pk)
        if not book.available:
            messages.error(request, 'This book is currently unavailable.')
        elif BorrowRecord.objects.filter(
            user=request.user,
            book=book,
            status=BorrowRecord.Status.BORROWED,
        ).exists():
            messages.error(request, 'You already have an active loan for this book.')
        else:
            BorrowRecord.objects.create(
                user=request.user,
                book=book,
                due_date=timezone.localdate() + timedelta(days=14),
            )
            book.available = False
            book.save(update_fields=('available',))
            messages.success(request, f'You borrowed "{book.title}".')
    return redirect('book_detail', pk=book.pk)


@login_required
@require_POST
def return_book(request, pk):
    record = get_object_or_404(
        BorrowRecord,
        pk=pk,
        user=request.user,
        status=BorrowRecord.Status.BORROWED,
    )
    with transaction.atomic():
        record = BorrowRecord.objects.select_for_update().get(pk=record.pk)
        record.status = BorrowRecord.Status.RETURNED
        record.returned_at = timezone.now()
        record.save(update_fields=('status', 'returned_at'))
        record.book.available = True
        record.book.save(update_fields=('available',))
    messages.success(request, f'"{record.book.title}" was returned.')
    return redirect('my_loans')


@login_required
def my_loans(request):
    records = BorrowRecord.objects.filter(user=request.user).select_related('book')
    return render(request, 'borrowing/my_loans.html', {'records': records})
