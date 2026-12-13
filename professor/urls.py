from django.urls import path
from . import views

urlpatterns = [
    path('cadastrarProfessor/', views.cadastrar, name='cadastrarProfessor'),
    path('cadastrarProfessor/', views.cadastrar, name='cadastrarProfessor/'),
    path('listarProfessor/', views.listar, name='listarProfessor'),
    path('listarProfessor/', views.listar, name='listarProfessor/'),
    path('pesquisarProfessor/', views.pesquisar, name='pesquisarProfessor'),
    path('pesquisarProfessor/', views.pesquisar, name='pesquisarProfessor/'),
    path('atualizarProfessor/<int:id>/', views.atualizar, name='atualizarProfessor'),
    path('atualizarProfessor/<int:id>/', views.atualizar, name='atualizarProfessor/'),
    path('excluirProfessor/<int:id>/', views.excluir, name='excluirProfessor'),
    path('excluirProfessor/<int:id>/', views.excluir, name='excluirProfessor/'),
]