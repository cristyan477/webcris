from django.contrib import admin
from django.urls import path
from django.urls import include
from . import views

urlpatterns = [
    path('', views.base, name='base'),
    path('', views.base, name='base2'),
    path('', views.base, name='base2/'),
    path('', include('app.urls')),
    path('',include('alunos.urls')),
    path('',include('professor.urls')),
    path('',include('livro.urls')),
    path('',include('matricular.urls')),
    path('',include('disciplina.urls')),
    path('admin/', admin.site.urls),
]
