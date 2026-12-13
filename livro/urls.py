from django.urls import path
import livro.views as views

urlpatterns = [
    path('listarLivro/', views.listar, name='listarLivro'),
    path('listarLivro/', views.listar, name='listarLivro/'),
    path('pesquisarLivro/', views.pesquisar, name='pesquisarLivro'),
    path('pesquisarLivro/', views.pesquisar, name='pesquisarLivro/'),
    path('cadastrarLivro/', views.cadastrar, name='cadastrarLivro'),
    path('cadastrarLivro/', views.cadastrar, name='cadastrarLivro/'),
    path('editarLivro/<int:id>/', views.editar, name='editarLivro'),
    path('editarLivro/<int:id>/', views.editar, name='editarLivro/'),
    path('excluirLivro/<int:id>/', views.excluir, name='excluirLivro'),
    path('excluirLivro/<int:id>/', views.excluir, name='excluirLivro/'),
]
