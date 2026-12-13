from django.urls import path
from . import views

urlpatterns = [
    path('listarDisciplina/', views.listar, name='listarDisciplina'),
    path('listarDisciplina/', views.listar, name='listarDisciplina/'),
    path('pesquisarDisciplina/', views.pesquisar, name='pesquisarDisciplina'),
    path('pesquisarDisciplina/', views.pesquisar, name='pesquisarDisciplina/'),
    path('cadastrarDisciplina/', views.cadastrar, name='cadastrarDisciplina'),
    path('cadastrarDisciplina/', views.cadastrar, name='cadastrarDisciplina/'),
    path('editarDisciplina/<int:id>/', views.editar, name='editarDisciplina'),
    path('editarDisciplina/<int:id>/', views.editar, name='editarDisciplina/'),
    path('excluirDisciplina/<int:id>/', views.excluir, name='excluirDisciplina'),
    path('excluirDisciplina/<int:id>/', views.excluir, name='excluirDisciplina/'),
]
