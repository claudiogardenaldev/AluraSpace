from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'populares/index.html')

def imagem(request):
    return render(request, 'populares/imagem.html')

def populares(request):
    return render(request, 'populares/populares.html')

def noticias(request):
    return render(request, 'populares/noticias.html')

def gerar(request):
    return render(request, 'populares/gerar.html')