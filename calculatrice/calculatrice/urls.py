from django.urls import path
from . import views

urlpatterns = [
    path('', views.calculatrice, name='calculatrice'),
]
