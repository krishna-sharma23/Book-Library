from django.shortcuts import render, get_object_or_404
from dataclasses import asdict
from django.http import HttpResponse, Http404, FileResponse, JsonResponse
from django.template import loader
import json
import re
from django.contrib.auth import get_user_model, login, logout
from django.contrib import messages
from django.db.models import Q
from .models import Book
from django.core.paginator import Paginator
from .sources.openlibrary import OpenLibrary

# Create your views here.
def members(request):
    return HttpResponse("Hello World")

def index(request):
    books = Book.objects.order_by("title", "id")
    page_obj = Paginator(books, 10).get_page(request.GET.get("page"))
    return render(request, "first.html", {"page_obj": page_obj})

def search(request):
    query = request.GET.get("q", "").strip()
    # print("search called:", repr(query))
    results = OpenLibrary().search(query) if query else []
    return JsonResponse({"results": [asdict(book) for book in results]})

def load_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, "book.html", {"book": book})

def download_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if not book.pdf_file:
        raise Http404("No PDF For This Book")
    return FileResponse(book.pdf_file.open("rb"), as_attachment=True, filename=f"{book.title}.pdf")
    