from django.db import models
from django.contrib.auth.models import User

class Thematique(models.Model):
    libelle = models.CharField(max_length=100, unique=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.libelle

class Note(models.Model):
    titre = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='logs', null=True, blank=True)
    categorie = models.ForeignKey(Thematique, on_delete=models.CASCADE, related_name='notes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre