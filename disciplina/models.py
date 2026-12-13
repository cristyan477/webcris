from django.db import models
from matricular.models import Matricular
from professor.models import Professor

class Disciplina(models.Model):
    matricula = models.ForeignKey(Matricular,on_delete=models.CASCADE)
    professor = models.ForeignKey(Professor,on_delete=models.SET_NULL,null=True,blank=True)
    nome = models.CharField(max_length=100)
    cargaHoraria = models.IntegerField()
    numeroDeAulas = models.IntegerField()

    def __str__(self):
        return self.nome
