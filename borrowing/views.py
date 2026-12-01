from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from django.views.generic import ListView

from .models import BorrowRecord
from .services import BorrowingError, borrow_book_for_user, return_borrow_record


@login_required
@require_POST
def borrow_book(request, pk):
    """Handle a request to borrow a book."""
    try:
        record = borrow_book_for_user(request.user, pk)
    except BorrowingError as exc:
        messages.error(request, str(exc))
    else:
        messages.success(request, f'You borrowed "{record.book.title}".')
    return redirect('book_detail', pk=pk)


@login_required
@require_POST
def return_book(request, pk):
    """Handle a request to return a borrowed book."""
    record = return_borrow_record(request.user, pk)
    messages.success(request, f'"{record.book.title}" was returned.')
    return redirect('my_loans')


class MyLoansView(LoginRequiredMixin, ListView):
    """Display the authenticated user's borrowing history."""

    model = BorrowRecord
    template_name = 'borrowing/my_loans.html'
    context_object_name = 'records'

    def get_queryset(self):
        return BorrowRecord.objects.filter(user=self.request.user).select_related('book')
