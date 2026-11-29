from django.shortcuts import render, redirect
from .models import Professor

def cadastrar_professor(request):
    if request.method == "POST":
        nome = request.POST["nome"]
        email = request.POST["email"]
        disciplina = request.POST["disciplina"]
        telefone = request.POST["telefone"]

        professor = Professor(
            nome=nome, email=email,
            disciplina=disciplina, telefone=telefone
        )
        professor.save()
        return redirect("listar_professores")

    return render(request, "professor/cadastrar.html")

def listar_professores(request):
    professores = Professor.objects.all()
    return render(request, "professor/listar.html", {"professores": professores})
