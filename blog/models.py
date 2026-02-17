from django.db import models
from django.contrib.auth.models import User # Importation du modèle User de Django

# Create your models here.

## ManyToMany relation example (not used in admin.py)
class Tag(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom

## ForeignKey relation n à 1
class Auteur(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom
    
class Article(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)
    auteur = models.ForeignKey(Auteur, on_delete=models.CASCADE)  # Relation n à 1 avec Auteur
    tags = models.ManyToManyField(Tag, blank=True)  # Relation n à n avec Tag
    est_publie = models.BooleanField(default=False)
    nb_vues = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.titre} par {self.auteur.nom}"

## OneToOne relation
class Profile(models.Model):
    user = models.OneToOneField(to=User, on_delete=models.CASCADE)  # Relation 1 à 1 avec User
    biographie = models.TextField()
    site_web = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"Profile de {self.user.username}"

