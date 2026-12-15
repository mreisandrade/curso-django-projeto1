from django.shortcuts import render
from django.http import HttpResponse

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
        'recipes/home.html', 
        context={
            'nome': 'Matheus Andrade'
        },
    )


def sobre(request):
    return HttpResponse('sobre')


def contato(request):
    return HttpResponse('contato')
