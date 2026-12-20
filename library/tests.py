from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Book, BorrowRecord

User = get_user_model()


class BorrowTests(TestCase):
    def setUp(self):
        self.s1 = User.objects.create_user("student1", password="pass12345")
        self.s2 = User.objects.create_user("student2", password="pass12345")
        self.lib = User.objects.create_user("lib", password="pass12345", is_staff=True)
        self.book = Book.objects.create(title="Django 101", author="A. Dev", isbn="1234567890123")
        self.record = BorrowRecord.objects.create(student=self.s2, book=self.book)

    def test_student_cannot_view_other_students_record(self):
        self.client.login(username="student1", password="pass12345")
        r = self.client.get(reverse("record_detail", args=[self.record.pk]))
        self.assertEqual(r.status_code, 404)

    def test_librarian_can_view_any_record(self):
        self.client.login(username="lib", password="pass12345")
        r = self.client.get(reverse("record_detail", args=[self.record.pk]))
        self.assertEqual(r.status_code, 200)

    def test_anonymous_borrow_redirects_and_creates_nothing(self):
        before = BorrowRecord.objects.count()
        r = self.client.post(reverse("borrow_request"), {"book_id": self.book.pk})
        self.assertEqual(r.status_code, 302)
        self.assertIn("/accounts/login/", r["Location"])
        self.assertEqual(BorrowRecord.objects.count(), before)

    def test_student_can_request_available_book(self):
        self.client.login(username="student1", password="pass12345")
        self.client.post(reverse("borrow_request"), {"book_id": self.book.pk})
        self.assertTrue(BorrowRecord.objects.filter(student=self.s1, book=self.book).exists())

    def test_unavailable_book_rejected(self):
        self.book.is_available = False
        self.book.save()
        self.client.login(username="student1", password="pass12345")
        self.client.post(reverse("borrow_request"), {"book_id": self.book.pk})
        self.assertFalse(BorrowRecord.objects.filter(student=self.s1).exists())

    def test_api_books_json(self):
        r = self.client.get("/api/books/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()[0]["title"], "Django 101")
