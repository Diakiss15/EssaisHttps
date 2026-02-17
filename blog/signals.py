from django.db.models.signals import post_save # Importation du signal post_save de Django
from django.db.models.signals import post_delete # Importation du signal post_delete de Django
from django.dispatch import receiver # Importation du décorateur receiver de Django il permet de connecter une fonction à un signal


from blog.models import Article 

@receiver(post_save, sender=Article) # Connecte la fonction mon_super_recepteur au signal post_save du modèle Article c'est à dire que la fonction sera appelée à chaque fois qu'un article est créé ou mis à jour c'est le rôle du décorateur receiver
def mon_super_recepteur(sender, instance, created, **kwargs):
    if created:
        print(f"\nUn nouvel article intitulé '{instance.titre}' a été créé.")
    else:
        print(f"\nL'article intitulé '{instance.titre}' a été mis à jour.")

@receiver(post_delete, sender=Article) # Connecte la fonction mon_super_recepteur_delete au signal post_delete du modèle Article c'est à dire que la fonction sera appelée à chaque fois qu'un article est créé ou mis à jour c'est le rôle du décorateur receiver
def mon_super_recepteur_delate(sender, instance, created, **kwargs):
    print(f"\nL'article intitulé '{instance.titre}' a été supprimé.")