from django.db import models

# Create your models here.
class Filiere(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Etudiant(models.Model):
    matricule = models.CharField(max_length=50, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    age = models.IntegerField()
    ville = models.CharField(max_length=100)
    Filiere = models.ForeignKey(Filiere, on_delete=models.CASCADE)