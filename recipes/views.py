from django.shortcuts import render
from django.http import HttpResponse

from utils.recipes.factory import make_recipe

# Criação das views (páginas)

# Create your views here.

# Função View atribuida ao path
# Recebe uma request (requisição)
# Deve retornar uma HTTPResponse (resposta HTTP)
def home(request):
    # A função render é utilizada para renderizar a página
    # Recebe a request e caminho do arquivo do template
    # O render busca esse arquivo dentro da pasta templates
    # context: Contexto, usado para enviar variáveis para o html
    return render(
        request, 
        'recipes/pages/home.html', 
        context={
            'recipes': [make_recipe() for _ in range(10)],
        },
    )


# Exibe uma receita
def recipe(request, id):
    # A função render é utilizada para renderizar a página
    # Recebe a request e caminho do arquivo do template
    # O render busca esse arquivo dentro da pasta templates
    # context: Contexto, usado para enviar variáveis para o html
    return render(
        request, 
        'recipes/pages/recipe-view.html', 
        context={
            'recipe': make_recipe(),
            # Flag se a página é de detalhes
            'is_detail_page': True,
        },
    )
