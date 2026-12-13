from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from .models import Matricular, SITUACOES
from alunos.models import Aluno

def matricular(request):
    if request.method == 'POST':
        numero = request.POST['numero']
        if Matricular.objects.filter(numero=numero).exists():
            contexto = {'alunos': Aluno.objects.all(), 'situacoes': SITUACOES,
                        'dados': request.POST, 'erro': 'Já existe uma matrícula com esse número.'}
            return render(request,'matricular/cadastrar.html',contexto)
        Matricular.objects.create(
            aluno_id=request.POST['aluno_id'],
            numero=numero,
            situacao=request.POST['situacao']
        )
        return redirect('listarMatricula')
    alunos = Aluno.objects.all()
    return render(request,'matricular/cadastrar.html',{'alunos': alunos, 'situacoes': SITUACOES, 'dados': {}})

def listar(request):
    matriculas = Matricular.objects.select_related('aluno')
    return render(request,'matricular/listarMatricular.html',{'matriculas':matriculas})

def pesquisar(request):
    numero = request.GET.get('numero','')
    matriculas = Matricular.objects.select_related('aluno').filter(
        Q(numero__icontains = numero) | Q(aluno__nome__icontains = numero)
    )
    return render(request,'matricular/pesquisarMatricular.html',{'matriculas':matriculas, 'busca': numero})

def editar(request, id):
    matricula = get_object_or_404(Matricular, id=id)
    erro = ''
    if request.method == 'POST':
        numero = request.POST.get('numero')
        if Matricular.objects.filter(numero=numero).exclude(id=id).exists():
            erro = 'Já existe uma matrícula com esse número.'
        else:
            matricula.aluno = get_object_or_404(Aluno, id=request.POST.get('aluno_id'))
            matricula.numero = numero
            matricula.situacao = request.POST.get('situacao')
            matricula.save()
            return redirect('listarMatricula')
    alunos = Aluno.objects.all()
    return render(request, 'matricular/editarMatricular.html',
                  {'matricula': matricula, 'alunos': alunos, 'situacoes': SITUACOES, 'erro': erro})

def excluir(request, id):
    matricula = get_object_or_404(Matricular, id=id)
    if request.method == 'POST':
        matricula.delete()
        return redirect('listarMatricula')
    return render(request, 'matricular/excluirMatricular.html', {'matricula': matricula})
