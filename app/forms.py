from django import forms
from .models import Book

class BookFormEdit(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'year', 'authors']

class BookFormAdd(forms.ModelForm):
    authors_names = forms.CharField(max_length=100)
    class Meta:
        model = Book
        fields = ['title', 'year']