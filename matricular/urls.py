from django.urls import path
from . import views

urlpatterns = [
    path('cadastrarMatricular/', views.matricular, name='cadastrarMatricula'),
    path('cadastrarMatricular/', views.matricular, name='cadastrarMatricula/'),
    path('listarMatricular/', views.listar, name='listarMatricula'),
    path('listarMatricular/', views.listar, name='listarMatricula/'),
    path('pesquisarMatricular/', views.pesquisar, name='pesquisarMatricula'),
    path('pesquisarMatricular/', views.pesquisar, name='pesquisarMatricula/'),
    path('editarMatricular/<int:id>/', views.editar, name='editarMatricula'),
    path('editarMatricular/<int:id>/', views.editar, name='editarMatricula/'),
    path('excluirMatricular/<int:id>/', views.excluir, name='excluirMatricula'),
    path('excluirMatricular/<int:id>/', views.excluir, name='excluirMatricula/'),
]
