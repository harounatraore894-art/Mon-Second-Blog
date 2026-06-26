from django.db import models
from django.conf import settings
from django.utils import timezone

class Arbre (models.Model) :

    essence = models.CharField(max_length = 200)
    description = models.TextField()
    date_decouverte = models.DateTimeField(default= timezone.now)
    date_inventaire = models.DateField(blank = True, null=True,)
    heure_inventaire = models.TimeField( blank=True, null=True )
    
    def inventorier(self) :
        self.date_inventaire = timezone.now()
        self.save()

    
    def __str__(self) :
        return self.essence

# Create your models here.
