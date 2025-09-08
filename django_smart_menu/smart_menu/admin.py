from django.contrib import admin
from .models import Menu, MenuItem

@admin.register(Menu)
class AdminMenu(admin.ModelAdmin):
    list_display = ['name', 'verbose_name']

@admin.register(MenuItem)
class AdminMenu(admin.ModelAdmin):
    list_display = ['menu', 'title', 'parent', 'url']
