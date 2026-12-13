from django.db.models import Q
from django.shortcuts import render,get_object_or_404,redirect
from .models import Aluno

def cadastrar(request):
    if request.method == 'POST':
        aluno = Aluno(
            nome = request.POST['nome'],
            idade = request.POST['idade'],
            email = request.POST['email'],
            endereco = request.POST['endereco'],
            tel = request.POST.get('tel', ''),
        )
        aluno.save()
        return redirect('listarAluno')
    return render(request, 'aluno/cadastrar.html')

def listar(request):
    alunos = Aluno.objects.all()
    return render(request,'aluno/listar.html',{'alunos':alunos})

def pesquisar(request):
    nome = request.GET.get('nome', '')
    alunos = Aluno.objects.filter(Q(nome__icontains = nome) | Q(email__icontains = nome))
    return render(request,'aluno/pesquisar.html',{'alunos': alunos, 'busca': nome})

def atualizar(request,id):
    aluno = get_object_or_404(Aluno,id=id)
    if request.method == 'POST':
        aluno.nome = request.POST.get('nome')
        aluno.email = request.POST.get('email')
        aluno.idade = request.POST.get('idade')
        aluno.endereco = request.POST.get('endereco')
        aluno.tel = request.POST.get('tel', aluno.tel)
        aluno.save()
        return redirect('listarAluno')
    return render(request,'aluno/atualizar.html',{'aluno': aluno})

def excluir(request,id):
    aluno = get_object_or_404(Aluno,id=id)
    if request.method == 'POST':
        aluno.delete()
        return redirect('listarAluno')
    return render(request,'aluno/excluir.html',{'aluno':aluno})
