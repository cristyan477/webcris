from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from .models import Professor

def cadastrar(request):
    if request.method == 'POST':
        professor = Professor(
            nome = request.POST['nome'],
            email = request.POST['email'],
            tel = request.POST['tel'],
        )
        professor.save()
        return redirect('listarProfessor')
    return render(request, 'professor/cadastrarprofessor.html')

def listar(request):
    professores = Professor.objects.all()
    return render(request,'professor/listarProf.html',{'professores':professores})

def pesquisar(request):
    nome = request.GET.get('nome', '')
    professores = Professor.objects.filter(Q(nome__icontains = nome) | Q(email__icontains = nome))
    return render(request, 'professor/pesquisarProf.html',{'professores': professores, 'busca': nome})

def atualizar(request,id):
    professor = get_object_or_404(Professor,id=id)
    if request.method == 'POST':
        professor.nome = request.POST.get('nome')
        professor.email = request.POST.get('email')
        professor.tel = request.POST.get('tel')
        professor.save()
        return redirect('listarProfessor')
    return render(request,'professor/atualizarProfessor.html',{'professor': professor})

def excluir(request,id):
    professor = get_object_or_404(Professor,id=id)
    if request.method == 'POST':
        professor.delete()
        return redirect('listarProfessor')
    return render(request, 'professor/excluirProfessor.html',{'professor': professor})
