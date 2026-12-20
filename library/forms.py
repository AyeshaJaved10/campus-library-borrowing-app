from django import forms
from .models import Book


class BorrowRequestForm(forms.Form):
    book_id = forms.IntegerField(min_value=1, error_messages={
        "required": "Please enter a book ID before submitting your request."})

    def clean_book_id(self):
        try:
            book = Book.objects.get(pk=self.cleaned_data["book_id"])
        except Book.DoesNotExist:
            raise forms.ValidationError("No book exists with that ID.")
        if not book.is_available:
            raise forms.ValidationError("This book is not available.")
        self.book = book
        return book.pk
