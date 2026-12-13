from django.db import models
from disciplina.models import Disciplina

class Livro(models.Model):
    titulo = models.CharField()
    autor = models.CharField()
    paginas = models.IntegerField()
    disciplina = models.ForeignKey(Disciplina,on_delete=models.SET_NULL,null=True,blank=True)

    def __str__(self):
        return self.titulo
