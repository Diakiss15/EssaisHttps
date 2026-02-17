from django.contrib import admin

from blog.models import Auteur # importation du modèle Auteur
from blog.models import Article # importation du modèle Article
from blog.models import Profile # importation du modèle Profile
from blog.models import Tag # importation du modèle Tag

## personnalisation de l'affichage du modèle Article dans l'admin Django
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'date_publication', 'est_publie', 'nb_vues') # champs à afficher dans la liste des articles
    list_filter = ('est_publie', 'date_publication', 'auteur') # filtres disponibles dans la liste des articles
    search_fields = ('titre', 'contenu', 'auteur__nom') # champs recherchables dans la liste des articles
    ordering = ('-date_publication',) # ordre par défaut des articles (du plus récent au plus ancien)

# Register your models here.
admin.site.register(Auteur) # enregistrement du modèle Auteur dans l'admin Django
admin.site.register(Article, ArticleAdmin) # enregistrement du modèle Article dans l'admin Django
admin.site.register(Profile) # enregistrement du modèle Profile dans l'admin Django
admin.site.register(Tag) # enregistrement du modèle Tag dans l'admin Django
