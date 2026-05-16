from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    return render(request, 'galeria/index.html')

def imagem(request):
    return render(request, 'galeria/imagem.html')

def populares(request):
    return render(request, 'galeria/populares.html')

def noticias(request):
    return render(request, 'galeria/noticias.html')

def gerar(request):
    return render(request, 'galeria/gerar.html')






