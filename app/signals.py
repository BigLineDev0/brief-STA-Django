from django.db.models.signals import pre_delete, post_save
from django.dispatch.dispatcher import receiver
import os

from .models import Note

@receiver(post_save, sender=Note)
def notification_note(sender, instance, created, **kwargs):
    if created:
        titre = instance.titre
        categorie = instance.categorie
        auteur = instance.user
        
    print("-" * 40)
    print("Nouvelle note a été ajouté.")
    
    print(f"Titre: {titre}")
    print(f"Catégorie: {categorie}")
    print(f"Auteur: {auteur}")
    print("-" * 40)


# Supprimer le fichier image associé lors de la suppression du log
@receiver(pre_delete, sender=Note)
def delete_post_image(sender, instance, **kwargs):
    if instance.image:
        if os.path.isfile(instance.image.path):
            os.remove(instance.image.path)