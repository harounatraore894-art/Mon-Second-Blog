from django.urls import path
from . import views


urlpatterns  = [
    path('', views.arbre_list, name='arbre_list'),
]