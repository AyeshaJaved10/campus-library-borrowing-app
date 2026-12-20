from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import BorrowRequestForm
from .models import Book, BorrowRecord


def is_librarian(user):
    return user.is_authenticated and (user.is_staff or user.groups.filter(name="Librarian").exists())


def records_for(user):
    """Librarians see everything; students only their own records."""
    qs = BorrowRecord.objects.select_related("book", "student")
    return qs if is_librarian(user) else qs.filter(student=user)


def catalogue(request):
    return render(request, "library/catalogue.html", {"books": Book.objects.order_by("title")})


@login_required
@require_POST
def borrow_request(request):
    form = BorrowRequestForm(request.POST)
    if form.is_valid():
        BorrowRecord.objects.create(student=request.user, book=form.book)  # student set server-side
        messages.success(request, f"Request submitted for “{form.book.title}”.")
        return redirect("my_requests")
    for errs in form.errors.values():
        for e in errs:
            messages.error(request, e)
    return redirect("catalogue")


@login_required
def my_requests(request):
    return render(request, "library/my_requests.html", {"records": records_for(request.user)})


@login_required
def record_detail(request, pk):
    record = get_object_or_404(records_for(request.user), pk=pk)  # 404 for other students' records
    return render(request, "library/record_detail.html", {"record": record})
