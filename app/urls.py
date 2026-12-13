from django.urls import path
import app.views as views

urlpatterns = [
    path('', views.index, name='index'),
    path('flexbox/', views.flexbox, name='flexbox'),
    path('grid/', views.grid, name='grid'),
    path('forms/', views.forms, name='forms'),
] 