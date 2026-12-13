from django.db import models
from alunos.models import Aluno

SITUACOES = ['Ativa', 'Trancada', 'Cancelada']

class Matricular(models.Model):
    aluno = models.ForeignKey(Aluno,on_delete=models.CASCADE)
    numero = models.CharField(max_length=20, unique=True)
    data = models.DateField(auto_now_add=True)
    situacao = models.CharField(max_length=20)

    def __str__(self):
        return self.numero
