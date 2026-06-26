from django.shortcuts import render
from .models import Arbre
from django.utils import timezone


def arbre_list(request):
    arbres = Arbre.objects.filter(date_inventaire__lte = timezone.now()).order_by('date_inventaire')
    return render(request, 'gestion/arbre_list.html', {'arbres':arbres})


# Create your views here.
