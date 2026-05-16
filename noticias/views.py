from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'noticias/index.html')

def imagem(request):
    return render(request, 'noticias/imagem.html')

def populares(request):
    return render(request, 'noticias/populares.html')

def noticias(request):
    return render(request, 'noticias/noticias.html')

def gerar(request):
    return render(request, 'noticias/gerar.html')