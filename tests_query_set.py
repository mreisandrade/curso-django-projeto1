from recipes.models import Recipe, Category

# Referência: https://docs.djangoproject.com/pt-br/3.2/ref/models/querysets/
# Para usar o shell do Django, digite o código:
# python manage.py shell
# Para encerrar o modo sheel, digite quit()

# Selecionando tudo do bd
categories = Category.objects.all()
recipes = Recipe.objects.all()

# Ordenando os itens
# 'id': crescente
# '-id': decrescente
categories.order_by('id', '-name')

# Percorrendo as receitas
for recipe in recipes.order_by('-id'):
    print(recipe.id, recipe.title)

# Pegando apenas a primeira ocorrência
recipe = recipes.order_by('-title').first()

# Buscando os campos
recipe._meta.get_fields()

# Nome do atributo
recipe._meta.get_fields()[0].name

# Valor do atributo
getattr(recipe, recipe._meta.get_fields()[0].name)
# Ou na forma mais utilizida
recipe.id

# Criando uma nova categoria
# Obs.: As queries no Django funcionam no modo lazy (preguiçoso),
# ou seja, só executa algo no bd quando é necessário
new_category = Category()
new_category.name = 'Sobremesa'
# Salvando no bd
new_category.save()

# Salvando direto sem a forma lazy
# Vai criar uma categoria sem dados (podem ser passados como argumento)
new_category = Category.objects.create()
Category.objects.create(name='Vegano')

# Atualizando a categoria
new_category.name = 'Doces'
new_category.save()

# Obtendo uma categoria com id específico
# get retorna uma excessão se não for encontrado um dado
other_category = Category.objects.get(id=3)
other_category.name = 'Vegano'
other_category.save()

# Deletando uma categoria do bd
other_category.delete()

# Filtro (retorna Query Set - Iterável)
# Filtro não retorna erro caso não encontrar nada
# apenas uma Query Set vazia
Category.objects.filter(id=8)
Category.objects.filter(id=8).first()
