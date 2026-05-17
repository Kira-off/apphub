from django.db import models
from django.contrib.auth.models import User

class AppItem(models.Model):
    CATEGORY_CHOICES = (
        ('messenger', 'Мессенджеры'),
        ('social', 'Соцсети/Развлечения'),
        ('ai', 'Нейросети/ИИ'),
        ('media', 'Видео/Музыка'),
        ('tools', 'Утилиты'),
        ('other', 'Другое'),
    )

    name = models.CharField(max_length=100, verbose_name='Название приложения')
    aliases = models.CharField(max_length=500, blank=True, default='', verbose_name='Альтернативные названия', help_text='Через запятую: ютуб,youtube,ютюб')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='Уникальный идентификатор')
    icon = models.ImageField(upload_to='icons/', blank=True, null=True, verbose_name='Иконка')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name='Категория')
    embed_url = models.URLField(blank=True, verbose_name='URL для iframe')
    external_url = models.URLField(blank=True, verbose_name='URL для новой вкладки')
    embed_supported = models.BooleanField(default=False, verbose_name='Поддерживает iframe')
    description = models.TextField(blank=True, verbose_name='Описание')
    is_active = models.BooleanField(default=True, verbose_name='Активно')
    order = models.IntegerField(default=0, verbose_name='Порядок отображения')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Приложение'
        verbose_name_plural = 'Приложения'

    def __str__(self):
        return self.name

class UserAppSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    app = models.ForeignKey(AppItem, on_delete=models.CASCADE, verbose_name='Приложение')
    last_visited = models.DateTimeField(auto_now=True, verbose_name='Последнее посещение')

    class Meta:
        verbose_name = 'Сессия пользователя'
        verbose_name_plural = 'Сессии пользователей'
        unique_together = ('user', 'app')

    def __str__(self):
        return f"{self.user.username} - {self.app.name}"
