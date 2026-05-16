from django.contrib import admin
from django.urls import path, include
from galeria.views import index, imagem, populares, noticias, gerar


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('imagem/', imagem, name='imagem'),
    path('populares/',populares,name='populares'),
    path('noticias/',noticias,name='noticias'),
    path('gerar/',gerar,name='gerar'),
]
