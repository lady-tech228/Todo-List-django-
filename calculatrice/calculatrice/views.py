from django.shortcuts import render

# Create your views here.
def calculatrice(request):
    resultat = ""
    expression = ""
    calcul = False  

    if request.method == "POST":
        expression = request.POST.get('expression', '')
        try:
            resultat = str(eval(expression))
            calcul = True  
        except:
            resultat = "Erreur"
            calcul = True
            
    return render(request, 'calculatrice.html', {
        'resultat': resultat, 
        'expression': expression, 
        'termine': calcul
    })