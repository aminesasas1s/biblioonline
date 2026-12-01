from django.db.models import Q
from django.views.generic import DetailView, ListView

from .models import Book, Category


class BookListView(ListView):
    """Display the book catalog with optional search and category filtering."""

    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        queryset = Book.objects.select_related('category').all()
        query = self.request.GET.get('q', '').strip()
        category_id = self.request.GET.get('category')

        if query:
            queryset = queryset.filter(
                Q(title__icontains=query)
                | Q(author__icontains=query)
                | Q(isbn__icontains=query)
            )
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'categories': Category.objects.all(),
            'query': self.request.GET.get('q', '').strip(),
            'selected_category': self.request.GET.get('category'),
        })
        return context


class BookDetailView(DetailView):
    """Display details for a single book."""

    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'
    queryset = Book.objects.select_related('category')


class CategoryDetailView(DetailView):
    """Display a category and all books belonging to it."""

    model = Category
    template_name = 'books/category_detail.html'
    context_object_name = 'category'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['books'] = self.object.books.select_related('category').all()
        return context
