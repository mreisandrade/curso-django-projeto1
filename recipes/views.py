from django.shortcuts import render
from django.http import HttpResponse

from utils.recipes.factory import make_recipe
from recipes.models import Recipe

# Criação das views (páginas)

# Create your views here.

# Função View atribuida ao path
# Recebe uma request (requisição)
# Deve retornar uma HTTPResponse (resposta HTTP)
def home(request):
    # Buscando a lista de receitas e ordenando os itens por ordem 
    # decrescente (-id) 
    # Por causa do filter, só serão exibidas as receitas publicadas
    recipes = Recipe.objects.filter(
        is_published=True,
    ).order_by('-id')

    # A função render é utilizada para renderizar a página
    # Recebe a request e caminho do arquivo do template
    # O render busca esse arquivo dentro da pasta templates
    # context: Contexto, usado para enviar variáveis para o html
    return render(
        request, 
        'recipes/pages/home.html', 
        context={
            'recipes': recipes,
        },
    )


def category(request, category_id):
    # Buscando a lista de receitas filtradas pelo id da categoria e 
    # ordenando os itens por ordem decrescente (-id)
    recipes = Recipe.objects.filter(
        # Busca dentro do campo category (foreign key) a variável id
        category__id=category_id,
        is_published=True,
    ).order_by('-id')

    # A função render é utilizada para renderizar a página
    # Recebe a request e caminho do arquivo do template
    # O render busca esse arquivo dentro da pasta templates
    # context: Contexto, usado para enviar variáveis para o html
    return render(
        request, 
        'recipes/pages/category.html', 
        context={
            'recipes': recipes,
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
