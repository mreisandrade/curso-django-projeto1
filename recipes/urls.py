# Este arquivo não vem por padrão no Django, foi criado
from django.urls import path

# As importações no Django são sempre referentes a raíz do projeto
# from recipes.views import home
# Quando temos vários importes de um módulo, melhor importá-lo inteiro
# e usar o namespacing dele
from recipes import views


# Namespacing usado na páginas HTML para exibir os links
# <app_name>:<name_da_url>
# recipes:recipe
app_name = 'recipes'

urlpatterns = [
    # Caminho da aplicação
    # Recebe dois argumentos iniciais:
    # route: caminho da aplicação (nunca começa com /, sempre termina com /)
    # view: função que renderiza a vizualização da página
    # Nome da página usada no HTML
    path('', views.home, name='home'), # Página inicial
    # Página de filtragem por categoria
    path('recipes/category/<int:category_id>/', views.category, name='category'), # Página inicial
    # URL dinâmica para exibir a receita
    # O parâmetro enviado para a view está entre <>
    # A função da view deve receber esse parâmetro como argumento
    # Antes da variável, separado por :, pode-se informar o tipo
    # de variável que será recebido (int, str, slug, uuid, path)
    path('recipes/<int:id>/', views.recipe, name='recipe'), # Página inicial
]
