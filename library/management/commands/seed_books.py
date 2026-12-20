from django.core.management.base import BaseCommand
from library.models import Book

BOOKS = [
    ("Two Scoops of Django", "Daniel Feldroy", "9780692915721", True),
    ("Python Crash Course", "Eric Matthes", "9781593279288", True),
    ("Clean Code", "Robert C. Martin", "9780132350884", False),
    ("Introduction to Algorithms", "Thomas Cormen", "9780262033848", True),
    ("Deep Learning", "Ian Goodfellow", "9780262035613", True),
    ("Operating System Concepts", "Silberschatz", "9781119800361", False),
    ("Computer Vision", "Richard Szeliski", "9783030343712", True),
    ("Database System Concepts", "Abraham Silberschatz", "9780078022159", True),
]

class Command(BaseCommand):
    help = "Load sample books"
    def handle(self, *a, **k):
        for t, au, i, av in BOOKS:
            Book.objects.get_or_create(isbn=i, defaults=dict(title=t, author=au, is_available=av))
        self.stdout.write(self.style.SUCCESS(f"{Book.objects.count()} books in catalogue"))
