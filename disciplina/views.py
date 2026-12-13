from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from .models import Disciplina
from matricular.models import Matricular
from professor.models import Professor

def cadastrar(request):
    if request.method == 'POST':
        matricula = get_object_or_404(Matricular, id=request.POST['matricula_numero'])
        Disciplina.objects.create(
            matricula=matricula,
            professor_id=request.POST.get('professor_id') or None,
            nome=request.POST['nome'],
            cargaHoraria=request.POST['cargaHoraria'],
            numeroDeAulas=request.POST['numerodeaulas']
        )
        return redirect('listarDisciplina')
    contexto = {'matriculas': Matricular.objects.select_related('aluno'), 'professores': Professor.objects.all()}
    return render(request, 'disciplina/cadastrar.html', contexto)

def listar(request):
    disciplinas = Disciplina.objects.select_related('matricula__aluno', 'professor')
    return render(request,'disciplina/listar.html',{'disciplinas':disciplinas})

def pesquisar(request):
    nome = request.GET.get('nome','')
    disciplinas = Disciplina.objects.select_related('matricula__aluno', 'professor').filter(
        Q(nome__icontains = nome) | Q(professor__nome__icontains = nome)
    )
    return render(request,'disciplina/pesquisar.html',{'disciplinas':disciplinas, 'busca': nome})

def editar(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)
    if request.method == 'POST':
        disciplina.nome = request.POST.get('nome')
        disciplina.cargaHoraria = request.POST.get('cargaHoraria')
        disciplina.numeroDeAulas = request.POST.get('numerodeaulas')
        disciplina.matricula = get_object_or_404(Matricular, id=request.POST.get('matricula_numero'))
        disciplina.professor_id = request.POST.get('professor_id') or None
        disciplina.save()
        return redirect('listarDisciplina')
    contexto = {'disciplina': disciplina, 'matriculas': Matricular.objects.select_related('aluno'),
                'professores': Professor.objects.all()}
    return render(request, 'disciplina/editar.html', contexto)

def excluir(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)
    if request.method == 'POST':
        disciplina.delete()
        return redirect('listarDisciplina')
    return render(request, 'disciplina/excluir.html', {'disciplina': disciplina})
