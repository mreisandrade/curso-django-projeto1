from django.contrib import admin
from recipes.models import Category, Recipe

# Registrar os models na parte administrativa do Django

# Register your models here.
# Registrando o model na área admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    ...


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    ...


# Registrando o model na área admin (outra forma)
# admin.site.register(Category, CategoryAdmin)
