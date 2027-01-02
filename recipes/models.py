from django.contrib.auth.models import User
from django.db import models

# Create your models here.

# OBS.: QUALQUER MUDANÇA NO CÓDIGO DOS MODELS, É NECESSÁRIO FAZER
# A MIGRAÇÃO 

# Classe de categoria
# Usada como campo de escolha na classe Recipe
class Category(models.Model):
    # Nome da categoria - Campo de texto
    name = models.CharField(max_length=65)

    # Chamado quando tentar chamar o model como string
    # Facilita a leitura na área de admin
    def __str__(self) -> str:
        return self.name


# CAMPOS DO MODEL - BASE
# title description slug
# preparation_time preparation_time_unit
# servings servings_unit
# preparation_step
# preparation_step_is_html
# created_at updated_at
# is_published
# cover
# category (Relação)
# Author (Relação)

# Criando um model Django
# Model é utilizado para fazer uma ligação com a base de dados
# Um model é uma tabela. As colunas das tabelas são os atributos 
# dessa classe
# Campos no Django: https://docs.djangoproject.com/pt-br/3.2/ref/models/fields/
class Recipe(models.Model):
    # Título - Campo de texto 
    # max_length: máximo de caracteres
    title = models.CharField(max_length=65)
    # Descrição - Campo de texto 
    description = models.CharField(max_length=165)
    # Slug - Campo especial indexado
    slug = models.SlugField()
    # Tempo de preparo - Campo numérico inteiro
    preparation_time = models.IntegerField()
    # Unidade do tempo de preparo - Campo de texto
    preparation_time_unit = models.CharField(max_length=65)
    # Quantidade de porções - Campo numérico inteiro
    servings = models.IntegerField()
    # Unidade da quantidade de porçõe - Campo de texto
    servings_unit = models.CharField(max_length=65)
    # Modo de preparo - Campo de texto ("ilimitado")
    preparation_step = models.TextField()
    # Modo de preparo é HTML? - Campo booleano
    # default: padrão (valor inicial)
    preparation_step_is_html = models.BooleanField(default=False)
    # Criado em - Campo de data
    # auto_now_add: apenas no momento da criação, adiciona a data
    created_at = models.DateTimeField(auto_now_add=True)
    # Atualizado em - Campo de data
    # auto_now: atualizada a data sempre que salvo
    updated_at = models.DateTimeField(auto_now=True)
    # Está publicado? - Campo booleano
    is_published = models.BooleanField(default=False)
    # Capa (Imagem) - Campo de imagens
    # upload_to: pasta para onde faz o upload
    # Neste caso, faz o upload para uma pasta organizada por ano,
    # mês e dia
    # É necessário instalar o Pillow para usar o campo de imagem
    cover = models.ImageField(
        upload_to='recipes/covers/%Y/%m/%d/',
        # Torna opcional enviar a imagem (pode ficar em branco)
        blank=True,
        # Valor padrão (vazio)
        default=''
    )
    # Categoria - Campo relacional (model Category)
    # Necessário fornecer a categoria e o que acontece quando o
    # o elemento é deletado (neste caso, configurado como nulo)
    # null: permite definir o campo como nulo
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        # Aceita ficar em branco (opcional)
        blank=True,
        default=None, # equivalente ao null
    )
    # Autor - Campo relacional (model User)
    # User é criado pelo próprio Django
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
    )

    def __str__(self) -> str:
        return self.title
