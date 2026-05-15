from django.contrib import admin
from .models import Thematique, Note

class NoteAdmin(admin.ModelAdmin):
    list_display = ['titre', 'categorie', 'user', 'date_ajout']
    list_filter = ('user', 'categorie')
    search_fields = ['titre', 'description']

class CategorieAdmin(admin.ModelAdmin):
    list_display = ['libelle', 'date_creation']
    search_fields = ['libelle', ]

admin.site.register(Thematique, CategorieAdmin)

admin.site.register(Note, NoteAdmin)