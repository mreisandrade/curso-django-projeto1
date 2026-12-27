"""
URL configuration for projeto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
# Para servir os arquivos estáticos e de media
from django.conf.urls.static import static
# Arquivo settings.py importado da forma correta
from django.conf import settings


urlpatterns = [
    path('admin/', admin.site.urls),
    # Adicionando os caminhos do app recipe com include
    # Recebe como argumento <nome_do_app>.<nome do arquivo>
    path('', include('recipes.urls')) # Página inicial '/'
    # Cria um subdomínio para o app
    # No app, o acesso passa a ser
    # recipes/, recipes/sobre/, recipes/contato/
    # path('recipes/', include('recipes.urls')) # Página inicial 'recipes/'
]

# Para servir os arquivos de media
urlpatterns += static(
    settings.MEDIA_URL, 
    document_root=settings.MEDIA_ROOT,
)

# Para servir os arquivos estáticos
urlpatterns += static(
    settings.STATIC_URL, 
    document_root=settings.STATIC_ROOT,
)
