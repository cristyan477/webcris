from django.urls import path
from . import views

urlpatterns = [
    path("cadlivros/", views.cadlivros, name="cadlivros"),
    path("listalivros/", views.listalivros, name="listalivros"),
]