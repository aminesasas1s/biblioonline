from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

from books.models import Book


class BorrowRecord(models.Model):
    class Status(models.TextChoices):
        BORROWED = 'borrowed', 'Borrowed'
        RETURNED = 'returned', 'Returned'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='borrow_records')
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name='borrow_records')
    borrowed_at = models.DateTimeField(default=timezone.now)
    due_date = models.DateField()
    returned_at = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.BORROWED)

    class Meta:
        ordering = ('-borrowed_at',)
        constraints = [
            models.UniqueConstraint(
                fields=('user', 'book'),
                condition=models.Q(status='borrowed'),
                name='unique_active_borrow_per_user',
            )
        ]

    def __str__(self):
        return f'{self.user.username} - {self.book.title}'

    @property
    def is_overdue(self):
        return self.status == self.Status.BORROWED and timezone.localdate() > self.due_date
