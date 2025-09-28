from django.shortcuts import render
from django.http import JsonResponse
from .rpa.coletor import executar_automacao

def home(request):
    return render(request, 'core/home.html')

def sobre(request):
    return render(request, 'core/sobre.html')

def iniciar_rpa(request):
    if request.method == "POST":
        url = request.POST.get("url", "").strip()

        if not url.startswith("http"):
            url = "https://" + url

        resultado = executar_automacao(url)
        return JsonResponse(resultado)

    return render(request, 'core/rpa.html')
