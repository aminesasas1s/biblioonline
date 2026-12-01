from django.contrib import admin
from .models import BorrowRecord


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'status', 'borrowed_at', 'due_date', 'returned_at')
    list_filter = ('status', 'due_date')
    search_fields = ('book__title', 'book__isbn', 'user__username')
