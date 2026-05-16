from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'gerar/index.html')


def imagem(request):
    return render(request, 'gerar/imagem.html')

def populares(request):
    return render(request, 'gerar/populares.html')

def noticias(request):
    return render(request, 'gerar/noticias.html')

def gerar(request):
    return render(request, 'gerar/gerar.html')

