from django.contrib import admin
from .models import Aluno, Curso

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'carga_horaria', 'ativo') 
    search_fields = ('nome',) 

@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'matricula', 'curso')
    search_fields = ('nome', 'matricula') 
    list_filter = ('curso',) 