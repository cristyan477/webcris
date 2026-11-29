from django.shortcuts import render, redirect
from .models import Aluno

def cadastrar(request):
    if request.method == "POST":
        nome = request.POST["nome"]
        idade = request.POST["idade"]
        email = request.POST["email"]
        telefone = request.POST["telefone"]
        endereco = request.POST["endereco"]
        matricula = request.POST["matricula"]
        cpf = request.POST["cpf"]

        aluno = Aluno(
            nome=nome, idade=idade, email=email, telefone=telefone,
            endereco=endereco, matricula=matricula, cpf=cpf
        )
        aluno.save()
        return redirect("listar_alunos")

    return render(request, "alunos/cadastrar.html")

def listar(request):
    alunos = Aluno.objects.all()
    return render(request, "alunos/listar.html", {"alunos": alunos})

def pesquisar(request):
    if request.method =='GET':
        nome = request.GET.get('nome','')
        alunos = Aluno.objects.filter(nome__icontains=nome)
        return render(request, 'alunos/pesquisar.html',{'alunos':alunos})
