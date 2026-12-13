from django.test import TestCase
from django.urls import reverse
from alunos.models import Aluno
from professor.models import Professor
from matricular.models import Matricular
from disciplina.models import Disciplina
from livro.models import Livro


class SistemaTests(TestCase):
    def setUp(self):
        self.aluno = Aluno.objects.create(nome="Maria", idade=20, email="m@x.com", endereco="Rua A", tel="7799", cnh="123")
        self.prof = Professor.objects.create(nome="Clesio", email="c@x.com", tel="7788")
        self.mat = Matricular.objects.create(aluno=self.aluno, numero="2026001", situacao="Ativa")
        self.disc = Disciplina.objects.create(matricula=self.mat, professor=self.prof, nome="Banco de Dados",
                                              cargaHoraria=60, numeroDeAulas=30)
        self.livro = Livro.objects.create(titulo="Python Fluente", autor="Luciano", paginas=800, disciplina=self.disc)

    def test_todas_as_paginas_abrem(self):
        r = self.client.get(reverse("base2/")); self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Alunos")
        for s in ["Aluno", "Professor", "Disciplina", "Livro", "Matricula"]:
            for a in ["cadastrar", "listar", "pesquisar"]:
                self.assertEqual(self.client.get(reverse(f"{a}{s}/")).status_code, 200, f"{a}{s}")
        for nome, obj in [("atualizarAluno/", self.aluno), ("excluirAluno/", self.aluno),
                          ("atualizarProfessor/", self.prof), ("excluirProfessor/", self.prof),
                          ("editarDisciplina/", self.disc), ("excluirDisciplina/", self.disc),
                          ("editarLivro/", self.livro), ("excluirLivro/", self.livro),
                          ("editarMatricula/", self.mat), ("excluirMatricula/", self.mat)]:
            self.assertEqual(self.client.get(reverse(nome, args=[obj.id])).status_code, 200, nome)

    def test_atividades_continuam_funcionando(self):
        self.assertEqual(self.client.get(reverse("base")).status_code, 200)
        self.assertEqual(self.client.get(reverse("atividade03/")).status_code, 200)

    def test_pesquisa(self):
        casos = [("pesquisarAluno/", "nome", "Mar", "Maria"), ("pesquisarProfessor/", "nome", "Cles", "Clesio"),
                 ("pesquisarDisciplina/", "nome", "Banco", "Banco de Dados"), ("pesquisarDisciplina/", "nome", "Clesio", "Banco de Dados"),
                 ("pesquisarLivro/", "titulo", "Python", "Python Fluente"), ("pesquisarLivro/", "titulo", "Banco", "Python Fluente"),
                 ("pesquisarMatricula/", "numero", "2026", "2026001"), ("pesquisarMatricula/", "numero", "Maria", "2026001")]
        for url, campo, termo, esperado in casos:
            self.assertContains(self.client.get(reverse(url), {campo: termo}), esperado)
            self.assertContains(self.client.get(reverse(url), {campo: "zzzz"}), "Nenhum registro")

    def test_crud_aluno_e_professor(self):
        self.client.post(reverse("cadastrarAluno/"), dict(nome="Joao", idade=19, email="j@x.com", endereco="B", tel="1", cnh="2"))
        j = Aluno.objects.get(nome="Joao")
        self.client.post(reverse("atualizarAluno/", args=[j.id]), dict(nome="Joao S", idade=19, email="j@x.com", endereco="B", tel="1", cnh="2"))
        j.refresh_from_db(); self.assertEqual(j.nome, "Joao S")
        self.client.post(reverse("excluirAluno/", args=[j.id])); self.assertFalse(Aluno.objects.filter(id=j.id).exists())

        self.client.post(reverse("cadastrarProfessor/"), dict(nome="Ana", email="a@x.com", tel="3"))
        a = Professor.objects.get(nome="Ana")
        self.client.post(reverse("atualizarProfessor/", args=[a.id]), dict(nome="Ana B", email="a@x.com", tel="3"))
        a.refresh_from_db(); self.assertEqual(a.nome, "Ana B")
        self.client.post(reverse("excluirProfessor/", args=[a.id])); self.assertFalse(Professor.objects.filter(id=a.id).exists())

    def test_crud_disciplina_livro_matricula_com_fk(self):
        self.client.post(reverse("cadastrarDisciplina/"), dict(matricula_numero=self.mat.id, professor_id=self.prof.id,
                         nome="Redes", cargaHoraria=40, numerodeaulas=20))
        d = Disciplina.objects.get(nome="Redes"); self.assertEqual(d.professor, self.prof); self.assertEqual(d.matricula, self.mat)
        self.client.post(reverse("editarDisciplina/", args=[d.id]), dict(matricula_numero=self.mat.id, professor_id="",
                         nome="Redes II", cargaHoraria=50, numerodeaulas=25))
        d.refresh_from_db(); self.assertIsNone(d.professor); self.assertEqual(d.cargaHoraria, 50)

        self.client.post(reverse("cadastrarLivro/"), dict(titulo="L1", autor="A", paginas=10, disciplina_id=d.id))
        l = Livro.objects.get(titulo="L1"); self.assertEqual(l.disciplina, d); self.assertEqual(str(l), "L1")
        self.client.post(reverse("editarLivro/", args=[l.id]), dict(titulo="L2", autor="A", paginas=11, disciplina_id=""))
        l.refresh_from_db(); self.assertEqual(l.titulo, "L2"); self.assertIsNone(l.disciplina)
        self.client.post(reverse("excluirLivro/", args=[l.id])); self.assertFalse(Livro.objects.filter(id=l.id).exists())

        self.client.post(reverse("cadastrarMatricula/"), dict(aluno_id=self.aluno.id, numero="M2", situacao="Trancada"))
        m = Matricular.objects.get(numero="M2")
        r = self.client.post(reverse("cadastrarMatricula/"), dict(aluno_id=self.aluno.id, numero="M2", situacao="Ativa"))
        self.assertContains(r, "Já existe uma matrícula"); self.assertEqual(Matricular.objects.filter(numero="M2").count(), 1)
        self.client.post(reverse("editarMatricula/", args=[m.id]), dict(aluno_id=self.aluno.id, numero="M2", situacao="Cancelada"))
        m.refresh_from_db(); self.assertEqual(m.situacao, "Cancelada")
        self.assertContains(self.client.get(reverse("listarMatricula/")), "Maria")
        self.client.post(reverse("excluirMatricula/", args=[m.id])); self.assertFalse(Matricular.objects.filter(id=m.id).exists())

        # excluir professor nao apaga disciplina; excluir disciplina nao apaga livro
        self.client.post(reverse("excluirProfessor/", args=[self.prof.id]))
        self.disc.refresh_from_db(); self.assertIsNone(self.disc.professor)
        self.client.post(reverse("excluirDisciplina/", args=[self.disc.id]))
        self.livro.refresh_from_db(); self.assertIsNone(self.livro.disciplina)

    def test_estilo_externo(self):
        r = self.client.get(reverse("listarAluno/"))
        self.assertContains(r, "styles/sistema.css"); self.assertNotContains(r, "<style")
