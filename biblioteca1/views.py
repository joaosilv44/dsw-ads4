from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from .models import Book, Author
from .forms import AutorForm, LivroForm
from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required


class ListarLivrosView(LoginRequiredMixin, ListView):
    model = Book
    template_name = 'listar_livros.html'
    context_object_name = 'books'
    ordering = ['title']


class CriarLivroView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = LivroForm
    template_name = "form_livro.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['modo_edicao'] = False
        context['livro'] = self.object

        return context

    def get_slug_field(self):
        autor = self.object.authors.first()

        return reverse_lazy(
            'author_detail',
            kwargs={'author_id': autor.id}
        )

    def form_valid(self, form):
        form.instance.registered_by = self.request.user
        return super().form_valid(form)

    
class EditarLivroView(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = LivroForm
    template_name = "form_livro.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
    
        context['modo_edicao'] = True
        context['livro'] = self.object
    
        return context

    def get_success_url(self):
        autor = self.object.authors.first()

        return reverse_lazy(
            'author_detail',
            kwargs={'author_id': autor.id}
        )

    def get_queryset(self):
        return Book.objects.filter(
        registered_by=self.request.user
    )


class CriarAutorView(LoginRequiredMixin, CreateView):
    model = Author
    form_class = AutorForm
    template_name = 'form_autor.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['autor'] = self.object

        return context

    def get_success_url(self):
        autor = self.object.authors.first()
        
        return reverse_lazy(
            'author_detail',
            kwargs={'author_id': autor.id}
        )

@login_required
def author_detail(request, author_id):
    author = get_object_or_404(Author, id=author_id)
    books = author.books.all()

    return render(request, "author_details.html", {
        "author": author,
        "books": books,
    })

@login_required
def cadastrar_autor(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            author = form.save()

            return redirect('author_detail', author_id=author.id)
    else:
        form = AutorForm()

    return render(request, "form_autor.html", {"form": form})
