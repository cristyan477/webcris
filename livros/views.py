from django.shortcuts import render, redirect
from .models import Livro

def cadlivros(request):
    if request.method == "POST":
        titulo = request.POST["titulo"]
        autor = request.POST["autor"]
        editora = request.POST["editora"]
        ano = request.POST["ano"]

        livro = Livro(titulo=titulo, autor=autor, editora=editora, ano=ano)
        livro.save()
        return redirect("listalivros")

    return render(request, "livros/cadlivros.html")

def listalivros(request):
    livros = Livro.objects.all()
    return render(request, "livros/listalivros.html", {"livros": livros})
