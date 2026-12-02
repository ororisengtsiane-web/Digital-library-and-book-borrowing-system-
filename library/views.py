from django.shortcuts import render
from .models import Book


def home(request):
    books = Book.objects.select_related(
        "author", "publisher"
    ).all()[:8]

    context = {
        "books": books,
        "total_books": Book.objects.count(),
    }

    return render(request, "library/home.html", context)


# Create your views here.
