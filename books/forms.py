# books/forms.py
from django import forms
from .models import Book, Rent
from django import forms
from .models import Book
from django import forms


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'available_copies']

class RentForm(forms.ModelForm):
    class Meta:
        model = Rent
        fields = ['book']
