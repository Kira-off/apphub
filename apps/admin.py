from django.contrib import admin
from .models import AppItem, UserAppSession

@admin.register(AppItem)
class AppItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'embed_supported', 'is_active', 'order']
    list_editable = ['is_active', 'order', 'embed_supported']
    list_filter = ['category', 'is_active', 'embed_supported']
    search_fields = ['name', 'aliases']
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        ('Основное', {
            'fields': ('name', 'slug', 'aliases', 'icon', 'category', 'description', 'is_active', 'order')
        }),
        ('Ссылки и встраивание', {
            'fields': ('embed_supported', 'embed_url', 'external_url'),
            'description': 'Если embed_supported=True, используется embed_url (iframe). '
                           'Иначе показывается заглушка с кнопкой на external_url.'
        }),
    )

@admin.register(UserAppSession)
class UserAppSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'app', 'last_visited']
    list_filter = ['user', 'app']
