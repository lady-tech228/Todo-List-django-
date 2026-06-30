from django.shortcuts import render, redirect
from .models import Etudiant, Filiere

def page_etudiant(request):
    if request.method == "POST":
        matricule = request.POST.get('matricule')
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        age = request.POST.get('age')
        ville = request.POST.get('ville')
        filiere_id = request.POST.get('filiere_id')

        Etudiant.objects.create(
            matricule=matricule,
            nom=nom,
            prenom=prenom,
            age=age,
            ville=ville,
            filiere_id=filiere_id
        )
        return redirect('page_etudiant') 

    
    etudiants = Etudiant.objects.all()
    filieres = Filiere.objects.all()
    
    return render(request, 'gestion/etudiants.html', {
        'etudiants': etudiants,
        'filieres': filieres
    })

def ajouter_filiere(request):
    if request.method == "POST":
        nom = request.POST.get('nom_filiere')
        Filiere.objects.create(nom=nom)
        return redirect('page_etudiant')
    
    return render(request, 'gestion/filiere.html')