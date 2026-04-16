from django.shortcuts import render
from django.http import HttpResponse 
from .models import Curso

def home(request):
    return HttpResponse("Bem-vindo ao Django!")

def detalhe_curso(request):
    curso = Curso.objects.first() 
    return render(request, 'core/detalhe.html', {'curso': curso})

def lista_cursos(request):
    cursos = Curso.objects.all() 
    return render(request, 'core/lista.html', {'cursos': cursos})