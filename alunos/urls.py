from django.urls import path
from . import views

urlpatterns = [
    path('cadastrarAluno/', views.cadastrar, name='cadastrarAluno'),

    path('listarAluno/', views.listar, name='listarAluno'),

    path('pesquisarAluno/', views.pesquisar, name='pesquisarAluno'),

    path('atualizarAluno/<int:id>/', views.atualizar, name='atualizarAluno'),
  
    path('excluirAluno/<int:id>/', views.excluir, name='excluirAluno'),
   
]