from django.urls import path, include
from . import views


urlpatterns = [
    path(
        '',
        views.ListarLivrosView.as_view(),
        name='listar_livros'
    ),
    path("autores/<int:author_id>/",views.author_detail,name="author_detail"),
    path(
        'autores/new/',
        views.CriarAutorView.as_view(),
        name="cadastrar_autor"),
   path(
    'livros/criar/',
    views.CriarLivroView.as_view(),
    name='criar_livro'
    ),
    path(
        '<int:pk>/editar/', views.EditarLivroView.as_view(),
        name='editar_livro'
    ),
    #path('<int:pk>/editar/',views.criar_editar_livro, name="editar_livro")
]
