from django.apps import AppConfig


class BlogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField' # Configuration par défaut pour les champs d'identifiant auto-incrémenté
    name = 'blog'

    def ready(self):
        import blog.signals # Importation du module signals pour connecter les signaux à l'application blog
