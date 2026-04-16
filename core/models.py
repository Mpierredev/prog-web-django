from django.db import models

class Curso(models.Model):
    nome = models.CharField(max_length=100) 
    carga_horaria = models.IntegerField() 
    ativo = models.BooleanField(default=True) 

    def __str__(self):
        return self.nome

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE) 
    matricula = models.CharField(max_length=20)

    def __str__(self):
        return self.nome