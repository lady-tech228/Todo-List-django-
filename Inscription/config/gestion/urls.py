from django.urls import path
from . import views 

urlpatterns =[
    path('',views.page_etudiant, name='page_etudiant'),
    path('filiere/nouvelle/', views.ajouter_filiere, name='ajouter_filiere'),
]