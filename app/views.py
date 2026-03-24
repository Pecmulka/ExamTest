from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from .models import Book, Author
from .forms import BookFormAdd, BookFormEdit

def index(request):
    books = Book.objects.all()
    authors = Author.objects.all()
    search = request.GET.get('search', '')
    if search:
        books = books.filter(title__icontains=search)

    sort = request.GET.get('sort', 'title')
    books = books.order_by(sort)
    filter = request.GET.get('filter', '')
    if filter:
        books = books.filter(authors__id=filter)

    return render(request, 'index.html', {'books': books,
                                          'authors': authors,
                                          'filter': filter,
                                          'search': search,
                                          'sort': sort})

def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.delete()
    return redirect('index')

def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookFormEdit(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('index')

    else:
        form = BookFormEdit(instance=book)

    return render(request, 'book_edit.html', {'form': form})


def book_add(request):
    if request.method == 'POST':
        form = BookFormAdd(request.POST)
        if form.is_valid():
            book = form.save()
            names = form.cleaned_data['authors_names'].split(',')

            for name in names:
                name = name.strip()
                if name:
                    author, created = Author.objects.get_or_create(name=name)
                    book.authors.add(author)
            return redirect('index')

    else:
        form = BookFormAdd

    return render(request, 'book_add.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'login.html', {'err': "Неверный логин или пароль"})

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('index')