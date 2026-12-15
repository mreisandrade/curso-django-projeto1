# Este arquivo não vem por padrão no Django, foi criado
from django.urls import path

# As importações no Django são sempre referentes a raíz do projeto
from recipes.views import home, sobre, contato


urlpatterns = [
    # Caminho da aplicação
    # Recebe dois argumentos iniciais:
    # route: caminho da aplicação (nunca começa com /, sempre termina com /)
    # view: função que renderiza a vizualização da página
    path('sobre/', sobre),
    path('contato/', contato),
    # Página inicial
    path('', home),
]
