from django.db.models import Q
from django.shortcuts import render,redirect,get_object_or_404
from .models import Livro
from disciplina.models import Disciplina

def cadastrar(request):
    if request.method == 'POST':
        livro = Livro(
            titulo = request.POST.get('titulo'),
            autor = request.POST.get('autor'),
            paginas = request.POST.get('paginas'),
            disciplina_id = request.POST.get('disciplina_id') or None,
        )
        livro.save()
        return redirect('listarLivro')
    disciplinas = Disciplina.objects.all()
    return render(request,'livro/cadastrarLivro.html',{'disciplinas': disciplinas})

def listar(request):
    livros = Livro.objects.select_related('disciplina')
    return render(request,'livro/listarLivro.html',{'livros':livros})

def pesquisar(request):
    titulo = request.GET.get('titulo','')
    livros = Livro.objects.select_related('disciplina').filter(
        Q(titulo__icontains = titulo) | Q(autor__icontains = titulo) | Q(disciplina__nome__icontains = titulo)
    )
    return render(request,'livro/pesquisarLivro.html',{'livros':livros, 'busca': titulo})

def editar(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.titulo = request.POST.get('titulo')
        livro.autor = request.POST.get('autor')
        livro.paginas = request.POST.get('paginas')
        livro.disciplina_id = request.POST.get('disciplina_id') or None
        livro.save()
        return redirect('listarLivro')
    disciplinas = Disciplina.objects.all()
    return render(request, 'livro/editarLivro.html', {'livro': livro, 'disciplinas': disciplinas})

def excluir(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.delete()
        return redirect('listarLivro')
    return render(request, 'livro/excluirLivro.html', {'livro': livro})
