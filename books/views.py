from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Book, Category


def book_list(request):
    query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category')
    books = Book.objects.select_related('category').all()
    if query:
        books = books.filter(
            Q(title__icontains=query)
            | Q(author__icontains=query)
            | Q(isbn__icontains=query)
        )
    if category_id:
        books = books.filter(category_id=category_id)
    return render(request, 'books/book_list.html', {
        'books': books,
        'categories': Category.objects.all(),
        'query': query,
        'selected_category': category_id,
    })


def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related('category'), pk=pk)
    return render(request, 'books/book_detail.html', {'book': book})


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    books = category.books.select_related('category').all()
    return render(request, 'books/category_detail.html', {
        'category': category,
        'books': books,
    })
