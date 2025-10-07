from django.shortcuts import render
from .models import Book, Category, Author
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView, ListView
from django.db.models import Q


def books_list(request):
    query = request.GET.get('q', '').strip()
    category_id = request.GET.get('category')

    books_qs = Book.objects.select_related('author').prefetch_related('categories').all()
    if query:
        books_qs = books_qs.filter(
            Q(title__icontains=query) |
            Q(author__name__icontains=query) |
            Q(categories__name__icontains=query)
        ).distinct()
    if category_id:
        books_qs = books_qs.filter(categories__id=category_id)

    books = books_qs.order_by('title')
    categories = Category.objects.all().order_by('name')
    context = {
        'books': books,
        'categories': categories,
        'active_category': int(category_id) if category_id else None,
        'query': query,
    }
    return render(request, 'library/books.html', context)


class BookCreateView(CreateView):
    model = Book
    fields = ['title', 'author', 'categories', 'published', 'cover']
    template_name = 'library/book_form.html'
    success_url = reverse_lazy('books_list')


class BookUpdateView(UpdateView):
    model = Book
    fields = ['title', 'author', 'categories', 'published', 'cover']
    template_name = 'library/book_form.html'
    success_url = reverse_lazy('books_list')


class BookDeleteView(DeleteView):
    model = Book
    template_name = 'library/book_confirm_delete.html'
    success_url = reverse_lazy('books_list')


# Author CRUD
class AuthorListView(ListView):
    model = Author
    template_name = 'library/author_list.html'
    context_object_name = 'authors'
    queryset = Author.objects.all().order_by('name')


class AuthorCreateView(CreateView):
    model = Author
    fields = ['name']
    template_name = 'library/author_form.html'
    success_url = reverse_lazy('author_list')


class AuthorUpdateView(UpdateView):
    model = Author
    fields = ['name']
    template_name = 'library/author_form.html'
    success_url = reverse_lazy('author_list')


class AuthorDeleteView(DeleteView):
    model = Author
    template_name = 'library/author_confirm_delete.html'
    success_url = reverse_lazy('author_list')


# Category CRUD
class CategoryListView(ListView):
    model = Category
    template_name = 'library/category_list.html'
    context_object_name = 'categories'
    queryset = Category.objects.all().order_by('name')


class CategoryCreateView(CreateView):
    model = Category
    fields = ['name']
    template_name = 'library/category_form.html'
    success_url = reverse_lazy('category_list')


class CategoryUpdateView(UpdateView):
    model = Category
    fields = ['name']
    template_name = 'library/category_form.html'
    success_url = reverse_lazy('category_list')


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'library/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')

# Create your views here.
