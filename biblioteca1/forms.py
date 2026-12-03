from django import forms
from django.core.exceptions import ValidationError
from datetime import date

from .models import Author, Book


class LivroForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['authors', 'categories', 'title', 'year', 'available', 'pages', 'isbn', 'cover']

        labels = {
            'authors': 'Autores',
            'categories': 'Categorias',
            'title': 'Título',
            'year': 'Ano',
            'available': 'Ativo',
            'pages': 'Páginas',
            'isbn': "ISBN",
            'cover': 'Capa',
        }

        error_messages = {
            'title': {
                'required': 'O título do livro é obrigatório.',
            },
            'year': {
                'required': 'O ano de publicação é obrigatório.',
                'invalid': 'Informe um ano válido.',
            },
            'authors': {
                'required': 'Selecione pelo menos um autor.',
            },
        }

        widgets = {
            'categories': forms.CheckboxSelectMultiple(),
        }


class AutorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'nationality']

        labels = {
            'name': 'Nome',
            'nationality': 'Nacionalidade',
        }

        error_messages = {
            'name': {
                'required': 'O nome do autor é obrigatório.',
            }
        }