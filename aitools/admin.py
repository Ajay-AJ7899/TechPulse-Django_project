from django.contrib import admin
from .models import Category, AITool


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(AITool)
class AIToolAdmin(admin.ModelAdmin):
    list_display = ('name', 'company', 'category', 'is_trending', 'rating')
    list_filter = ('category', 'is_trending')
    search_fields = ('name', 'company', 'description')
    prepopulated_fields = {'slug': ('name',)}
